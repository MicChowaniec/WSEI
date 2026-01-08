from fastapi import Request
from fastapi.responses import RedirectResponse


def require_login(request: Request):
    if "user" not in request.session:
        return RedirectResponse("/login")


def require_admin(request: Request):
    user = request.session.get("user")
    if not user or user["role"] != "admin":
        return RedirectResponse("/")
