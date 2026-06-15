from fastapi import APIRouter, Request, Form, HTTPException, Query, Path
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
from dependencies import books_repo

router = APIRouter(prefix="/books", tags=["books"])
templates = Jinja2Templates(directory="templates")

@router.get("/",  response_class = HTMLResponse)
def books_list(request: Request, page: int = Query(1, ge=1)):
    per_page = 10
    start = (page - 1) * per_page
    end = page * per_page
    books = books_repo.get_all()[start:end]
    return templates.TemplateResponse(
        request=request,
        name="books/list.html",
        context={
            "books": books,
            "page": page,
            "per_page": per_page
        }
    )


@router.get("/{book_id}", response_class = HTMLResponse)
def get_book(request: Request, book_id: int = Path(..., gt=0)):
    book = books_repo.get_book(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return templates.TemplateResponse(
        request=request,
        name="books/book.html",
        context={
            "book": book
            }
        )


@router.get("/{book_id}/edit", response_class = HTMLResponse)
def book_edit_form(request: Request, book_id: int):
    book = books_repo.get_book(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return templates.TemplateResponse(
        request=request,
        name="books/edit.html",
        context={
            "book": book
        }
    )

@router.post("/{book_id}/edit")
def edit_book(
        book_id: int,
        title: str = Form(...),
        author: str = Form(...)
):
    edited_book = books_repo.update(book_id, title = title, author = author)
    if edited_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return RedirectResponse(url=f"/books/{book_id}", status_code=303)

@router.get("/{book_id}/delete", response_class = HTMLResponse)
def book_delete_form(request: Request, book_id: int):
    book = books_repo.get_book(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return templates.TemplateResponse(
        request=request,
        name="books/delete.html",
        context={
            "book": book
        }
    )

@router.post("/{book_id}/delete")
def book_delete(book_id: int):
    if not books_repo.delete(book_id):
        raise HTTPException(status_code=404, detail="Book not found")
    return RedirectResponse(url=f"/books", status_code=303)