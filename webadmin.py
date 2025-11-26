from starlette.applications import Starlette
from starlette_admin.contrib.sqla import Admin, ModelView

from models import User, Product, Category
from models.base import db

app = Starlette()

admin = Admin(db._engine, base_url='/', title="Aiogram Adminka")

admin.add_view(ModelView(User))
admin.add_view(ModelView(Product))
admin.add_view(ModelView(Category))

admin.mount_to(app)
