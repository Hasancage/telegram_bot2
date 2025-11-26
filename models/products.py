from sqlalchemy import BigInteger, String, ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Model, CreatedBaseModel


class Category(Model):
    name: Mapped[str] = mapped_column(String(255))
    products: Mapped[list['Product']] = relationship('Product', back_populates='category')

    def __str__(self):
        return self.name


class Product(CreatedBaseModel):
    name: Mapped[str] = mapped_column(String(255))
    price: Mapped[float] = mapped_column(Float)
    category_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('categories.id', ondelete='CASCADE'))
    category: Mapped['Category'] = relationship('Category', back_populates='products')

    def __repr__(self):
        return f"{self.id} {self.name} - {self.price}"
