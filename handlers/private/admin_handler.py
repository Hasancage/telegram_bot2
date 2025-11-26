from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from filters import IsAdminFilter
from models import User

admin_router = Router()

admin_router.message.filter(IsAdminFilter())


@admin_router.message(CommandStart())
async def admin_start_handler(message: Message):
    await message.answer('Siz adminsiz!')
