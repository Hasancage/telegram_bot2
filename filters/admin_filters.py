from typing import Any

from aiogram.filters import Filter
from aiogram.types import Message

from config import settings
from models import User


class IsSuperUserFilter(Filter):

    async def __call__(self, message: Message, **kwargs: Any):
        return message.from_user.id == settings.SUPER_ADMIN


class IsAdminFilter(Filter):

    async def __call__(self, message: Message, **kwargs: Any):
        admins = User.filter(is_admin=True)

        for admin in admins:
            if message.from_user.id == admin.id:
                return True

        return False
