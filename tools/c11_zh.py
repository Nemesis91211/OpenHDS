"""Bilingual display resources for OWON HDS272S_1 V11.1.2 (C11)."""
import os
import re
import struct
from pathlib import Path
from types import SimpleNamespace

import targets


# The stock scope status bar passes a literal as the label, and the generator
# output switch passes one directly to the text renderer.
STATUS_CALLS = (0x0804CCC4, 0x0804CCFC, 0x0804CD1E, 0x0804CD40, 0x0804CD64, 0x0804CD86)
GENERATOR_CALLS = (0x0803740E, 0x0803748A)
GLYPH_ROOM = 0x10000
FONT_12PX = Path(__file__).with_name("fonts") / "wenquanyi-12.hex"


def layout(stock):
    if stock.NAME != "c11":
        raise targets.TargetError("--ui-zh requires --target c11")
    result = SimpleNamespace(**{key: value for key, value in vars(stock).items() if key.isupper()})
    start = stock.BASE + stock.STOCK_LEN
    table_size = stock.SCPI_TABLE[1] - stock.SCPI_TABLE[0]
    result.UI_ZH = True
    result.SCPI_TABLE = (start, start + table_size)
    result.GLYPH_AREA = (start + table_size, start + table_size + GLYPH_ROOM)
    result.REGIONS = [("FLASH", ".text", result.GLYPH_AREA[1], stock.SLOT_END)]
    result.TAIL = result.FAR_REGION = "FLASH"
    return result


def rasterizer(font_path):
    from PIL import Image, ImageDraw, ImageFont

    fonts = {size: ImageFont.truetype(str(font_path), size * 4) for size in (12, 18)}

    for face in fonts.values():
        try:
            axes = face.get_variation_axes()
        except OSError:
            continue
        face.set_variation_by_axes([475 if axis["name"] == b"Weight" else axis["default"] for axis in axes])

    def bitmap(char, size):
        font = fonts[size]
        left, top, right, bottom = font.getbbox(char)
        if right <= left or bottom <= top:
            raise ValueError(f"no outline for {char!r}")
        canvas = Image.new("L", (right - left, bottom - top))
        ImageDraw.Draw(canvas).text((-left, -top), char, fill=255, font=font)
        box = canvas.getbbox()
        if box is None:
            raise ValueError(f"empty outline for {char!r}")
        glyph = canvas.crop(box)
        glyph.thumbnail((size - 1, size - 1), Image.Resampling.LANCZOS)
        cell = Image.new("L", (size, size))
        cell.paste(glyph, ((size - glyph.width) // 2, (size - glyph.height + 1) // 2))
        row_bytes = (size + 7) // 8
        pixels = cell.load()
        packed = bytearray(size * row_bytes)
        for y in range(size):
            for x in range(size):
                if pixels[x, y] >= 104:
                    packed[y * row_bytes + x // 8] |= 0x80 >> (x % 8)
        if not any(packed):
            raise ValueError(f"empty bitmap for {char!r}")
        return packed

    return bitmap


def load_font_12px():
    """Read the native dot matrix as 12 rows of two bytes, most significant bit first."""
    glyphs = {}
    for line in FONT_12PX.read_text(encoding="ascii").splitlines():
        entry = line.partition("#")[0].strip()
        if not entry:
            continue
        code_point, rows = entry.split(maxsplit=1)
        bitmap = bytes.fromhex(rows)
        if len(bitmap) != 24 or not any(bitmap) or any(byte & 0x0F for byte in bitmap[1::2]):
            raise ValueError(f"Invalid 12px glyph U+{code_point} in {FONT_12PX}")
        glyphs[chr(int(code_point, 16))] = bitmap
    return glyphs


def add_glyphs(target, original, put, source, font):
    """Append glyphs and redirect the stock UTF-8 lookup and blitter to the two extended tables."""
    font_path = Path(font) if font else Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts" / "NotoSansSC-VF.ttf"
    if not font_path.is_file():
        raise SystemExit("Pass --cjk-font with a Noto Sans SC font file")
    required = {
        char
        for path in Path(source).iterdir() if path.suffix in (".c", ".h")
        for char in re.findall(r"[\u3000-\u303f\u3400-\u9fff\uff00-\uffef]", path.read_text(encoding="utf-8"))
    }
    render = rasterizer(font_path)
    native_fonts = {12: load_font_12px()}
    cursor, end = target.GLYPH_AREA

    def read(addr, length):
        offset = addr - target.BASE
        return original[offset:offset + length]

    def checked_put(addr, expected, value):
        if read(addr, len(expected)) != expected:
            raise SystemExit(f"Unexpected stock glyph instruction or literal at {addr:#010x}")
        put(addr, value)

    def append(data):
        nonlocal cursor
        addr = cursor
        cursor = (cursor + len(data) + 3) & ~3
        if cursor > end:
            raise SystemExit("The extended glyph tables exceed their application-tail allocation")
        put(addr, data)
        return addr

    # The lookup uses NUL-terminated triples. Its 16-bit index is also used by the blitter.
    # Font 3 uses 18x18 glyphs. The other font sizes use the 12x12 CJK table.
    specs = [
        (18, 0x08050362, 0x080378D8, 0x08032FEC, 0x0803305C),
        (12, 0x080542CE, 0x080378DC, 0x08032FF2, 0x08033060),
    ]
    for (addr, length, pointer), (size, pixels, pixel_literal, deref, list_literal) in zip(target.CJK_LISTS, specs):
        prefix = read(addr, length)
        if len(prefix) % 3 != 1 or prefix[-1] != 0:
            raise SystemExit(f"Invalid stock CJK code list at {addr:#010x}")
        chars = prefix[:-1].decode("utf-8")
        if len(chars) * 3 != len(prefix) - 1:
            raise SystemExit(f"Uneven stock CJK code list at {addr:#010x}")
        stride = size * ((size + 7) // 8)
        missing = "".join(char for char in sorted(required) if char not in chars)
        native = native_fonts.get(size, {})
        glyphs = read(pixels, stride * len(chars)) + b"".join(native.get(char) or render(char, size) for char in missing)
        new_pixels = append(glyphs)
        new_list = append(prefix[:-1] + missing.encode("utf-8") + b"\0\0\0")
        checked_put(pixel_literal, struct.pack("<I", pixels), struct.pack("<I", new_pixels))
        checked_put(list_literal, struct.pack("<I", pointer), struct.pack("<I", new_list))
        checked_put(deref, bytes.fromhex("0268"), bytes.fromhex("0246"))  # ldr r2,[r0] -> mov r2,r0
        print(f"CJK {size}px: {len(chars)} stock slots; {len(missing)} added glyphs "
              f"({sum(char in native for char in missing)} native bitmaps)")


def patch_status_calls(target, original, put, branch, symbols):
    for sites, callee, wrapper in (
        (STATUS_CALLS, 0x0801E050, "ui_stock_status"),
        (GENERATOR_CALLS, 0x080374D0, "ui_stock_generator"),
    ):
        for site in sites:
            offset = site - target.BASE
            if original[offset:offset + 4] != branch(site, callee):
                raise SystemExit(f"Unexpected stock status renderer call at {site:#010x}")
            put(site, branch(site, symbols[wrapper]))
