import asyncio
import logging
import os

from aiohttp import web
from aiogram import Bot, Dispatcher
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.storage.memory import MemoryStorage

from config import get_bot_token, get_db_path
from database import Database
from handlers.admin import router as admin_router
from handlers.menu import router as menu_router
from handlers.registration import router as registration_router
from locales import BOT_DESCRIPTION, BOT_SHORT_DESCRIPTION


async def on_startup(bot: Bot, db: Database) -> None:
    await db.init()
    try:
        await bot.set_my_description(BOT_DESCRIPTION)
        await bot.set_my_short_description(BOT_SHORT_DESCRIPTION)
    except TelegramAPIError as exc:
        logging.warning("Bot description yangilanmadi: %s", exc)


async def start_health_server() -> web.AppRunner | None:
    """Render/PaaS Web Service port tekshiruvi uchun yengil HTTP server."""
    port_raw = os.getenv("PORT", "").strip()
    if not port_raw:
        return None

    async def health(_request: web.Request) -> web.Response:
        return web.Response(text="OK")

    app = web.Application()
    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", int(port_raw))
    await site.start()
    logging.info("Health server 0.0.0.0:%s portda ishga tushdi", port_raw)
    return runner


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    bot = Bot(token=get_bot_token())
    db = Database(get_db_path())
    dp = Dispatcher(storage=MemoryStorage())

    dp.include_router(admin_router)
    dp.include_router(registration_router)
    dp.include_router(menu_router)

    await on_startup(bot, db)
    runner = await start_health_server()
    try:
        await dp.start_polling(bot, db=db)
    finally:
        if runner:
            await runner.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
