from fastapi import APIRouter, HTTPException, status
from schemas.schema import BookCreate, BookPatch, BookPut, BookRead
from database import SessionDep
from repository import BookRepository

api_router = APIRouter(
    prefix="/books"
)

@api_router.get("", response_model=list[BookRead])
async def get_all_books(session: SessionDep):
    return await BookRepository.get_all_books(session)

@api_router.get("/{book_id}")
async def get_book_by_id(book_id: int, session: SessionDep):
    book = await BookRepository.get_book_by_id(book_id, session)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book

@api_router.post("", response_model=BookRead)
async def create_book(book_item: BookCreate, session: SessionDep):
    book = await BookRepository.add_book(book_item, session)
    return book

@api_router.put("/{book_id}", response_model=BookRead)
async def change_book_completely(book_id: int, book_model: BookPut, session: SessionDep):
    book = await BookRepository.get_book_by_id(book_id, session)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return await BookRepository.put_book(book, book_model, session)

@api_router.patch("/{book_id}", response_model=BookRead)
async def change_book_partially(book_id: int, book_model: BookPatch, session: SessionDep):
    book = await BookRepository.get_book_by_id(book_id, session)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return await BookRepository.patch_book(book, book_model, session)

@api_router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int, session: SessionDep):
    book = await BookRepository.get_book_by_id(book_id, session)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    await BookRepository.delete_book(book, session)