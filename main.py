import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher

from config import settings
from handlers.private import user_router, admin_router, superadmin_router
from models.base import db

dp = Dispatcher()


def startup(bot: Bot):
    db.create_all()


async def main() -> None:
    bot = Bot(settings.BOT_TOKEN)

    dp.startup.register(startup)

    dp.include_routers(*[
        superadmin_router,
        admin_router,
        user_router,
    ])
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
