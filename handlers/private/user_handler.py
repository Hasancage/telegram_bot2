from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from models import User

user_router = Router()


@user_router.message(CommandStart())
async def admin_start_handler(message: Message):
    user_data = message.from_user.model_dump(include={'id', 'first_name', 'last_name', 'username'})
    User.create(**user_data)
    await message.answer('Siz usersiz!')
