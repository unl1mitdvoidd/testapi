from sqlalchemy.orm import Mapped, mapped_column
from database import Model

class BookModel(Model):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    author: Mapped[str] = mapped_column(nullable=False)
    year: Mapped[int | None]
    pages: Mapped[int | None]
    is_read: Mapped[bool] = mapped_column(nullable=False, default=False)