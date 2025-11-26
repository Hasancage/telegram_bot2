from sqlalchemy import BigInteger, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from models.base import CreatedBaseModel


class User(CreatedBaseModel):
    username: Mapped[str] = mapped_column(String(33), nullable=True)
    first_name: Mapped[str] = mapped_column(String(65))
    last_name: Mapped[str] = mapped_column(String(65), nullable=True)
    phone: Mapped[str] = mapped_column(String(15), nullable=True)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False)

    def __str__(self):
        return self.first_name
