from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, KeyboardButton, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton, \
    CallbackQuery
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

from filters import IsSuperUserFilter
from models import User

superadmin_router = Router()

superadmin_router.message.filter(IsSuperUserFilter())
superadmin_router.callback_query.filter(IsSuperUserFilter())


@superadmin_router.message(CommandStart())
async def admin_start_handler(message: Message):
    rkm = ReplyKeyboardBuilder()
    rkm.add(KeyboardButton(text='users'))
    await message.answer('Siz super adminsiz!', reply_markup=rkm.as_markup(resize_keyboard=True))


@superadmin_router.message(lambda msg: msg.text == 'users')
async def admin_start_handler(message: Message):
    users = User.get_all()
    ikm = InlineKeyboardBuilder()
    for user in users:
        ikm.row(
            InlineKeyboardButton(text=f"{user.id} - {user.first_name}", callback_data=f'user_{user.id}'),
            InlineKeyboardButton(text='Admin' + (' emas', '')[user.is_admin],
                                 callback_data=f'superuser_make_admin_{user.id}-{int(user.is_admin)}')
        )

    await message.answer('userlar royhati!', reply_markup=ikm.as_markup())


@superadmin_router.callback_query(F.data.startswith('superuser_make_admin_'))
async def admin_make_admin_handler(callback: CallbackQuery):
    _id = callback.data.removeprefix('superuser_make_admin_')
    _id, status = _id.split('-')
    User.update(_id, is_admin=not int(status))

    users = User.get_all()
    ikm = InlineKeyboardBuilder()
    for user in users:
        ikm.row(
            InlineKeyboardButton(text=f"{user.id} - {user.first_name}", callback_data=f'user_{user.id}'),
            InlineKeyboardButton(text='Admin' + (' emas', '')[user.is_admin],
                                 callback_data=f'superuser_make_admin_{user.id}-{int(user.is_admin)}')
        )

    await callback.message.edit_reply_markup(reply_markup=ikm.as_markup())
