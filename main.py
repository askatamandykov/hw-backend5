from fastapi import FastAPI, Request
from routers import books
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from dependencies import books_repo

app = FastAPI(title="hw-backend5")

templates = Jinja2Templates(directory="templates")

app.include_router(books.router)

@app.get("/", response_class = HTMLResponse)
def home_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={}
    )