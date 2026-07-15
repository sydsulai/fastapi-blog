from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

from variables.defaultvariables import posts

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", include_in_schema=False, response_class=templates.TemplateResponse, name="home")
def home(request: Request):
    return templates.TemplateResponse(request,"home.html", {"posts": posts})

@app.get("/api/posts")
def get_posts():
    return posts

@app.get("/api/template", include_in_schema=False)
def get_template(request: Request):
    return templates.TemplateResponse(request,"home.html", {"posts": posts})
