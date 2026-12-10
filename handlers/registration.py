import logging
from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramAPIError
from aiogram.filters import CommandObject, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, ReplyKeyboardRemove

from config import get_channels
from database import Database
from keyboards import (
    channels_keyboard,
    lang_keyboard,
    main_menu_keyboard,
    phone_keyboard,
    regions_keyboard,
)
from locales import REGIONS, TEXTS
from states import RegistrationStates

logger = logging.getLogger(__name__)
router = Router()


async def _get_user_lang(db: Database, user_id: int) -> str:
    user = await db.get_user(user_id)
    if user and user.get("language") in ("uz", "ru"):
        return user["language"]
    return "uz"


async def _resolve_inviter_id(db: Database, args: str | None) -> int | None:
    if not args:
        return None
    arg = args.strip()
    if arg.startswith("ref_"):
        code = arg[4:].strip()
        inviter = await db.get_user_by_ref_code(code)
        return inviter["user_id"] if inviter else None
    if arg.isdigit():
        return int(arg)
    return None


@router.message(CommandStart())
async def cmd_start(message: Message, command: CommandObject, state: FSMContext, db: Database) -> None:
    await state.clear()
    user = message.from_user
    if not user:
        return

    invited_by = await _resolve_inviter_id(db, command.args)

    await db.upsert_user_start(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        invited_by=invited_by,
    )

    text = ""
    if invited_by and invited_by != user.id:
        inviter = await db.get_user(invited_by)
        if inviter:
            inviter_name = inviter.get("full_name") or inviter.get("first_name") or "Do'stingiz"
            text += TEXTS["invited"].format(name=inviter_name)

    text += TEXTS["select_lang"]
    await state.set_state(RegistrationStates.waiting_lang)
    await message.answer(text, reply_markup=lang_keyboard())


@router.callback_query(F.data.startswith("lang:"))
async def process_language(callback: CallbackQuery, state: FSMContext, db: Database) -> None:
    lang = callback.data.split(":", 1)[1]
    if lang not in ("uz", "ru"):
        lang = "uz"

    await db.set_language(callback.from_user.id, lang)
    await state.update_data(lang=lang)
    await state.set_state(RegistrationStates.waiting_name)

    await callback.answer()
    if callback.message:
        await callback.message.answer(TEXTS[lang]["welcome_step1"])


@router.message(RegistrationStates.waiting_name)
async def process_full_name(message: Message, state: FSMContext, db: Database) -> None:
    lang = await _get_user_lang(db, message.from_user.id)
    text = (message.text or "").strip()

    if len(text) < 3:
        await message.answer(TEXTS[lang]["invalid_name"])
        return

    await db.set_full_name(message.from_user.id, text)
    await state.set_state(RegistrationStates.waiting_phone)
    await message.answer(TEXTS[lang]["step2_phone"], reply_markup=phone_keyboard(lang))


@router.message(RegistrationStates.waiting_phone, F.contact)
async def process_phone_contact(message: Message, state: FSMContext, db: Database) -> None:
    lang = await _get_user_lang(db, message.from_user.id)
    phone = message.contact.phone_number

    await db.set_phone(message.from_user.id, phone)
    await state.set_state(RegistrationStates.waiting_region)

    await message.answer("✔️", reply_markup=ReplyKeyboardRemove())
    await message.answer(TEXTS[lang]["step3_region"], reply_markup=regions_keyboard(lang))


@router.message(RegistrationStates.waiting_phone)
async def process_phone_invalid(message: Message, db: Database) -> None:
    lang = await _get_user_lang(db, message.from_user.id)
    await message.answer(TEXTS[lang]["invalid_phone"], reply_markup=phone_keyboard(lang))


@router.callback_query(RegistrationStates.waiting_region, F.data.startswith("region:"))
async def process_region(callback: CallbackQuery, state: FSMContext, db: Database) -> None:
    lang = await _get_user_lang(db, callback.from_user.id)
    idx_str = callback.data.split(":", 1)[1]
    regions = REGIONS.get(lang, REGIONS["uz"])

    if not idx_str.isdigit() or int(idx_str) >= len(regions):
        await callback.answer()
        return

    region_name = regions[int(idx_str)]
    await db.set_region(callback.from_user.id, region_name)
    await state.set_state(RegistrationStates.waiting_channels)

    channels = get_channels()
    await callback.answer()
    if callback.message:
        await callback.message.answer(
            TEXTS[lang]["step4_channels"],
            reply_markup=channels_keyboard(lang, channels),
        )


@router.callback_query(RegistrationStates.waiting_channels, F.data == "check_subs")
async def process_check_subscriptions(
    callback: CallbackQuery, state: FSMContext, bot: Bot, db: Database
) -> None:
    lang = await _get_user_lang(db, callback.from_user.id)
    channels = get_channels()
    user_id = callback.from_user.id

    all_subscribed = True
    for ch in channels:
        try:
            member = await bot.get_chat_member(chat_id=ch.chat_id, user_id=user_id)
            if member.status not in ("member", "administrator", "creator"):
                all_subscribed = False
                break
        except TelegramAPIError as exc:
            logger.warning("Kanal tekshirishda xatolik (%s): %s", ch.chat_id, exc)
            all_subscribed = False
            break

    if not all_subscribed:
        await callback.answer(TEXTS[lang]["not_subscribed"], show_alert=True)
        return

    await db.complete_registration(user_id)
    await state.clear()
    await callback.answer()
    if callback.message:
        await callback.message.answer(TEXTS[lang]["registered_done"])
        await callback.message.answer(
            TEXTS[lang]["main_menu_welcome"],
            reply_markup=main_menu_keyboard(lang),
        )
