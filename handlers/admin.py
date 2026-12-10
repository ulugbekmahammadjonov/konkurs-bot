import csv
import io
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import BufferedInputFile, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message

from config import get_admin_ids
from database import Database

router = Router()


def _is_admin(user_id: int) -> bool:
    return user_id in get_admin_ids()


def _admin_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="👥 Oxirgi foydalanuvchilar", callback_data="admin:recent")],
            [InlineKeyboardButton(text="📥 Excel (CSV) yuklab olish", callback_data="admin:export")],
            [InlineKeyboardButton(text="🎲 Random g‘olib tanlash", callback_data="admin:random")],
        ]
    )


@router.message(Command("admin"))
async def cmd_admin(message: Message, db: Database) -> None:
    if not message.from_user or not _is_admin(message.from_user.id):
        return

    total, registered = await db.get_admin_stats()
    text = (
        "🛠 <b>Admin panel</b>\n\n"
        f"👤 Jami start bosganlar: <b>{total}</b>\n"
        f"✅ To‘liq ro‘yxatdan o‘tganlar: <b>{registered}</b>\n"
        f"⏳ Jarayonda: <b>{max(0, total - registered)}</b>"
    )
    await message.answer(text, parse_mode="HTML", reply_markup=_admin_keyboard())


@router.callback_query(F.data == "admin:recent")
async def admin_recent_users(callback: CallbackQuery, db: Database) -> None:
    if not _is_admin(callback.from_user.id):
        await callback.answer("Ruxsat yo‘q", show_alert=True)
        return

    users = await db.get_recent_users(limit=20)
    await callback.answer()
    if not callback.message:
        return

    if not users:
        await callback.message.answer("Hozircha foydalanuvchilar yo‘q.")
        return

    lines = ["👥 <b>Oxirgi 20 ta foydalanuvchi:</b>\n"]
    for idx, u in enumerate(users, start=1):
        status = "✅" if u["is_registered"] else "⏳"
        name = u.get("full_name") or u.get("first_name") or "Noma’lum"
        uname = f"@{u['username']}" if u.get("username") else f"id:{u['user_id']}"
        phone = u.get("phone") or "—"
        region = u.get("region") or "—"
        lines.append(f"{idx}. {status} <b>{name}</b> ({uname}) | {phone} | {region}")

    await callback.message.answer("\n".join(lines), parse_mode="HTML")


@router.callback_query(F.data == "admin:export")
async def admin_export_csv(callback: CallbackQuery, db: Database) -> None:
    if not _is_admin(callback.from_user.id):
        await callback.answer("Ruxsat yo‘q", show_alert=True)
        return

    users = await db.get_all_users()
    await callback.answer()
    if not callback.message:
        return

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["User ID", "Username", "Ism-familiya", "Telefon", "Hudud", "Til", "Ro'yxatdan o'tgan", "Sana"])
    for u in users:
        writer.writerow([
            u["user_id"],
            u.get("username") or "",
            u.get("full_name") or u.get("first_name") or "",
            u.get("phone") or "",
            u.get("region") or "",
            u.get("language") or "",
            "Ha" if u.get("is_registered") else "Yo'q",
            u.get("created_at") or "",
        ])

    data = output.getvalue().encode("utf-8-sig")
    doc = BufferedInputFile(data, filename="ishtirokchilar.csv")
    await callback.message.answer_document(doc, caption=f"📊 Jami {len(users)} ta foydalanuvchi")


@router.callback_query(F.data == "admin:random")
async def admin_random_winner(callback: CallbackQuery, db: Database) -> None:
    if not _is_admin(callback.from_user.id):
        await callback.answer("Ruxsat yo‘q", show_alert=True)
        return

    winner = await db.get_random_winner()
    await callback.answer()
    if not callback.message:
        return

    if not winner:
        await callback.message.answer("Hozircha to‘liq ro‘yxatdan o‘tgan ishtirokchilar yo‘q.")
        return

    name = winner.get("full_name") or winner.get("first_name") or "Noma’lum"
    uname = f"@{winner['username']}" if winner.get("username") else f"id:{winner['user_id']}"
    await callback.message.answer(
        "🎉 <b>Random g‘olib:</b>\n\n"
        f"👤 {name} ({uname})\n"
        f"📱 {winner.get('phone') or '—'}\n"
        f"📍 {winner.get('region') or '—'}",
        parse_mode="HTML",
    )
