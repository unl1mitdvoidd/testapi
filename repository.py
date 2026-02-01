from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from models.model import BookModel
from schemas.schema import BookCreate, BookPatch, BookPut
from typing import Sequence

class BookRepository:
    @classmethod
    async def get_all_books(cls, session: AsyncSession) -> Sequence[BookModel]:
        query = select(BookModel)
        result = await session.execute(query)
        books = result.scalars().all()
        return books
    @classmethod
    async def get_book_by_id(cls, book_id: int, session: AsyncSession) -> BookModel | None:
        query = select(BookModel).where(BookModel.id == book_id)
        result = await session.execute(query)
        return result.scalar_one_or_none()
    @classmethod
    async def add_book(cls, data: BookCreate, session: AsyncSession) -> BookModel:
        book_dict = data.model_dump()
        book_item = BookModel(**book_dict)
        session.add(book_item)
        await session.commit()
        await session.refresh(book_item)
        return book_item
    @classmethod
    async def put_book(cls, book: BookModel, put_book: BookPut, session: AsyncSession) -> BookModel:
        book.title = put_book.title
        book.author = put_book.author
        book.year = put_book.year
        book.pages = put_book.pages
        book.is_read = put_book.is_read
        await session.commit()
        await session.refresh(book)
        return book
    @classmethod
    async def patch_book(cls, book: BookModel, patch_book: BookPatch, session: AsyncSession) -> BookModel:
        if patch_book.title is not None:
            book.title = patch_book.title
        if patch_book.author is not None:
            book.author = patch_book.author
        if patch_book.year is not None:
            book.year = patch_book.year
        if patch_book.pages is not None:
            book.pages = patch_book.pages
        if patch_book.is_read is not None:
            book.is_read = patch_book.is_read
        await session.commit()
        await session.refresh(book)
        return book
    @classmethod
    async def delete_book(cls, book: BookModel, session: AsyncSession) -> None:
        await session.delete(book)
        await session.commit()