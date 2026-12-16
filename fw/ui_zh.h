#ifndef UI_ZH_H
#define UI_ZH_H

#if defined(FW_UI_ZH) && FW_UI_ZH
#include <stdint.h>

/* The stock UI already reads and saves this byte in system/table.bin. */
enum { UI_CHINESE, UI_ENGLISH };
#define FW_UI_LANGUAGE (*(volatile uint8_t *)(FWA(0x20001C60) + 8u))
#define UI_TEXT(en, zh) (FW_UI_LANGUAGE == UI_CHINESE ? (zh) : (en))
#define UI_TEXT_SIZE(en, zh) (zh)
const char *ui_menu_text(const char *text);
#else
#define UI_TEXT(en, zh) (en)
#define UI_TEXT_SIZE(en, zh) (en)
static inline const char *ui_menu_text(const char *text) { return text; }
#endif

#endif
