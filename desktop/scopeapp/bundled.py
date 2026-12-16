"""The HDS272S bilingual firmware included in a local Windows build."""
from pathlib import Path

from . import package

PATH = Path(__file__).with_name("firmware") / "Scope.upp"
MODEL = "HDS272S_1"
VERSION = "V11.1.2"
APP_SIZE = 0xE0000
LANGUAGE_HELP = "在仪器上短按 System 键，在第一行「语言 / Language」用左右键切换简体中文和 English。"


def read(path):
    firmware = package.read(path)
    if (firmware.model, firmware.version, firmware.app_size) != (MODEL, VERSION, APP_SIZE):
        raise package.PackageError(f"内置固件应为 {MODEL} {VERSION} 的完整 OpenHDS 应用固件")
    if firmware.has_fpga or firmware.build is None:
        raise package.PackageError("内置固件应只包含 OpenHDS 应用并带有构建号")
    return firmware
