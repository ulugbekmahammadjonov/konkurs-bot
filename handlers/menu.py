from aiogram import Bot, F, Router
from aiogram.types import Message

from database import Database
from keyboards import main_menu_keyboard, share_keyboard
from locales import MENU_BUTTONS, TEXTS

router = Router()

PROFILE_TEXTS = {MENU_BUTTONS["uz"]["profile"], MENU_BUTTONS["ru"]["profile"]}
INVITE_TEXTS = {MENU_BUTTONS["uz"]["invite"], MENU_BUTTONS["ru"]["invite"]}
RATING_TEXTS = {MENU_BUTTONS["uz"]["rating"], MENU_BUTTONS["ru"]["rating"]}
PRIZES_TEXTS = {MENU_BUTTONS["uz"]["prizes"], MENU_BUTTONS["ru"]["prizes"]}
RULES_TEXTS = {MENU_BUTTONS["uz"]["rules"], MENU_BUTTONS["ru"]["rules"]}


async def _get_lang(db: Database, user_id: int) -> str:
    user = await db.get_user(user_id)
    if user and user.get("language") in ("uz", "ru"):
        return user["language"]
    return "uz"


@router.message(F.text.in_(PROFILE_TEXTS))
async def show_profile(message: Message, db: Database) -> None:
    user_id = message.from_user.id
    user = await db.get_user(user_id)
    if not user:
        return
    lang = user.get("language") if user.get("language") in ("uz", "ru") else "uz"
    ref_code = await db.ensure_ref_code(user_id)
    total, counted, uncounted = await db.get_referral_stats(user_id)

    text = TEXTS[lang]["profile"].format(
        full_name=user.get("full_name") or "—",
        phone=user.get("phone") or "—",
        region=user.get("region") or "—",
        ref_code=ref_code,
        total=total,
        counted=counted,
        uncounted=uncounted,
    )
    await message.answer(text, reply_markup=main_menu_keyboard(lang))


@router.message(F.text.in_(INVITE_TEXTS))
async def show_invite(message: Message, bot: Bot, db: Database) -> None:
    user_id = message.from_user.id
    lang = await _get_lang(db, user_id)
    ref_code = await db.ensure_ref_code(user_id)
    me = await bot.get_me()
    ref_link = f"https://t.me/{me.username}?start=ref_{ref_code}"

    text = TEXTS[lang]["invite"].format(ref_link=ref_link)
    await message.answer(text, reply_markup=share_keyboard(lang, ref_link))


@router.message(F.text.in_(RATING_TEXTS))
async def show_rating(message: Message, db: Database) -> None:
    user_id = message.from_user.id
    lang = await _get_lang(db, user_id)
    leaders = await db.get_leaderboard(limit=10)
    rank, points = await db.get_user_rank_and_points(user_id)

    lines = [TEXTS[lang]["rating_header"]]
    if not leaders:
        lines.append(TEXTS[lang]["rating_empty"])
    else:
        for idx, row in enumerate(leaders, start=1):
            unit = "ball" if lang == "uz" else "баллов"
            lines.append(f"{idx}. {row['name']} — {row['points']} {unit}\n")

    rank_display = str(rank) if rank is not None else "—"
    lines.append(TEXTS[lang]["rating_footer"].format(rank=rank_display, points=points))

    await message.answer("".join(lines), reply_markup=main_menu_keyboard(lang))


@router.message(F.text.in_(PRIZES_TEXTS))
async def show_prizes(message: Message, db: Database) -> None:
    lang = await _get_lang(db, message.from_user.id)
    await message.answer(TEXTS[lang]["prizes"], reply_markup=main_menu_keyboard(lang))


@router.message(F.text.in_(RULES_TEXTS))
async def show_rules(message: Message, db: Database) -> None:
    lang = await _get_lang(db, message.from_user.id)
    await message.answer(TEXTS[lang]["rules"], reply_markup=main_menu_keyboard(lang))
