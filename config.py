import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

BOT_NAME = "Yutuq"  # "Daryo" o'rniga biroz o'zgartirilgan nom


@dataclass(frozen=True)
class ChannelConfig:
    title: str
    chat_id: str  # @username yoki -100... ID
    url: str


# Namuna uchun 3 ta kanal (o'zingizning haqiqiy kanallaringizga almashtirishingiz mumkin)
DEFAULT_CHANNELS = [
    ChannelConfig(title='📢 "Yutuq" rasmiy', chat_id="@yutuq_rasmiy", url="https://t.me/yutuq_rasmiy"),
    ChannelConfig(title='📢 "Yutuq Lifestyle"', chat_id="@yutuq_lifestyle", url="https://t.me/yutuq_lifestyle"),
    ChannelConfig(title='📢 "Yutuq LIVE"', chat_id="@yutuq_live", url="https://t.me/yutuq_live"),
]


def get_bot_token() -> str:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token or token == "your_telegram_bot_token_here":
        raise RuntimeError("BOT_TOKEN .env faylida ko'rsatilmagan!")
    return token


def get_db_path() -> str:
    return os.getenv("DB_PATH", "konkurs.db").strip()


def get_admin_ids() -> list[int]:
    raw = os.getenv("ADMIN_IDS", "").strip()
    if not raw:
        return []
    return [int(x.strip()) for x in raw.split(",") if x.strip().isdigit()]


def get_channels() -> list[ChannelConfig]:
    raw = os.getenv("CHANNELS", "").strip()
    if not raw:
        return DEFAULT_CHANNELS
    items = [x.strip() for x in raw.split(",") if x.strip()]
    channels: list[ChannelConfig] = []
    for idx, ch in enumerate(items):
        default_title = DEFAULT_CHANNELS[idx].title if idx < len(DEFAULT_CHANNELS) else f"📢 Kanal {idx + 1}"
        if ch.startswith("@"):
            channels.append(ChannelConfig(title=default_title, chat_id=ch, url=f"https://t.me/{ch[1:]}"))
        else:
            channels.append(ChannelConfig(title=default_title, chat_id=ch, url="https://t.me/"))
    return channels
