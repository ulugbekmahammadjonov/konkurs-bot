from urllib.parse import quote
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)
from config import ChannelConfig
from locales import MENU_BUTTONS, REGIONS, TEXTS


def lang_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🇺🇿 O‘zbekcha", callback_data="lang:uz")],
            [InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang:ru")],
        ]
    )


def phone_keyboard(lang: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=TEXTS[lang]["phone_btn"], request_contact=True)]
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


def regions_keyboard(lang: str) -> InlineKeyboardMarkup:
    regions = REGIONS.get(lang, REGIONS["uz"])
    rows: list[list[InlineKeyboardButton]] = []
    for i in range(0, len(regions), 2):
        row = [
            InlineKeyboardButton(text=regions[i], callback_data=f"region:{i}")
        ]
        if i + 1 < len(regions):
            row.append(
                InlineKeyboardButton(text=regions[i + 1], callback_data=f"region:{i + 1}")
            )
        rows.append(row)
    return InlineKeyboardMarkup(inline_keyboard=rows)


def channels_keyboard(lang: str, channels: list[ChannelConfig]) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text=ch.title, url=ch.url)]
        for ch in channels
    ]
    rows.append(
        [InlineKeyboardButton(text=TEXTS[lang]["check_btn"], callback_data="check_subs")]
    )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def main_menu_keyboard(lang: str) -> ReplyKeyboardMarkup:
    btns = MENU_BUTTONS.get(lang, MENU_BUTTONS["uz"])
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=btns["profile"]), KeyboardButton(text=btns["invite"])],
            [KeyboardButton(text=btns["rating"]), KeyboardButton(text=btns["prizes"])],
            [KeyboardButton(text=btns["rules"])],
        ],
        resize_keyboard=True,
    )


def share_keyboard(lang: str, ref_link: str) -> InlineKeyboardMarkup:
    share_text = TEXTS[lang]["share_text"]
    share_url = f"https://t.me/share/url?url={quote(ref_link)}&text={quote(share_text)}"
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=TEXTS[lang]["share_btn"], url=share_url)]
        ]
    )
