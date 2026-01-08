from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from pathlib import Path

# ROUTERY
from app.api.routes import router as shop_router
from app.auth.routes import router as auth_router
from app.api.admin import router as admin_router

# -------------------------------------------------
# BASE DIR
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent

# -------------------------------------------------
# FASTAPI APP
# -------------------------------------------------
app = FastAPI(title="Mini E-Commerce")

# -------------------------------------------------
# SESSION MIDDLEWARE (LOGIN)
# -------------------------------------------------
app.add_middleware(
    SessionMiddleware,
    secret_key="super-secret-key-change-me",
)

# -------------------------------------------------
# STATIC FILES
# -------------------------------------------------
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)

# -------------------------------------------------
# TEMPLATES (JINJA2)
# -------------------------------------------------
templates = Jinja2Templates(directory=BASE_DIR / "templates")
app.state.templates = templates

# -------------------------------------------------
# ROUTERS
# -------------------------------------------------
app.include_router(auth_router)
app.include_router(shop_router)
app.include_router(admin_router)
