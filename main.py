from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exception_handlers import http_exception_handler, request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import text
from starlette.exceptions import HTTPException as StarletteHTTPException

from database import DbSession, engine
from routers import vrijwilligers
from schemas import TEAMS


@asynccontextmanager
async def lifespan(_app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(title="Crewplanner", lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

app.include_router(vrijwilligers.router, prefix="/api/vrijwilligers", tags=["vrijwilligers"])


@app.middleware("http")
async def beveiligingsheaders(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response


@app.get("/health")
async def health(db: DbSession):
    try:
        await db.execute(text("SELECT 1"))
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Database niet bereikbaar") from exc
    return {"status": "ok"}


@app.get("/", include_in_schema=False, name="home")
async def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"title": "Vrijwilligers"})


@app.get("/vrijwilligers/nieuw", include_in_schema=False, name="vrijwilliger_nieuw")
async def vrijwilliger_nieuw(request: Request):
    return templates.TemplateResponse(request, "vrijwilliger_nieuw.html", {"title": "Vrijwilliger toevoegen", "teams": TEAMS})


@app.get("/vrijwilligers/{vrijwilliger_id}", include_in_schema=False, name="vrijwilliger")
async def vrijwilliger_pagina(request: Request, vrijwilliger_id: int):
    return templates.TemplateResponse(request, "vrijwilliger.html", {"title": "Vrijwilliger", "vrijwilliger_id": vrijwilliger_id})


@app.get("/teamleider", include_in_schema=False, name="teamleider")
async def teamleider(request: Request):
    return templates.TemplateResponse(request, "teamleider.html", {"title": "Voor teamleiders", "teams": TEAMS})


@app.exception_handler(StarletteHTTPException)
async def http_fout(request: Request, exception: StarletteHTTPException):
    if request.url.path.startswith("/api"):
        return await http_exception_handler(request, exception)
    melding = exception.detail or "Er ging iets mis. Controleer je verzoek en probeer het opnieuw."
    return templates.TemplateResponse(
        request,
        "error.html",
        {"title": exception.status_code, "status_code": exception.status_code, "melding": melding},
        status_code=exception.status_code,
    )


@app.exception_handler(RequestValidationError)
async def validatiefout(request: Request, exception: RequestValidationError):
    if request.url.path.startswith("/api"):
        return await request_validation_exception_handler(request, exception)
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "title": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "melding": "Ongeldig verzoek. Controleer wat je hebt ingevuld.",
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
    )
