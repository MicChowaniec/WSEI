from fastapi import APIRouter, Request, Form, status
from fastapi.responses import RedirectResponse

from app.auth.service import authenticate, register_user

router = APIRouter()


@router.get("/login")
def login_form(request: Request):
    return request.app.state.templates.TemplateResponse(
        "login.html", {"request": request}
    )


@router.post("/login")
def login(request: Request, email: str = Form(...), password: str = Form(...)):
    user = authenticate(email, password)
    if not user:
        return request.app.state.templates.TemplateResponse(
            "login.html",
            {"request": request, "error": "Invalid credentials"},
        )

    request.session["user"] = {
        "email": user["email"],
        "role": user["role"],
    }
    return RedirectResponse("/", status_code=status.HTTP_302_FOUND)


@router.get("/register")
def register_form(request: Request):
    return request.app.state.templates.TemplateResponse(
        "register.html", {"request": request}
    )


@router.post("/register")
def register(request: Request, email: str = Form(...), password: str = Form(...)):
    try:
        register_user(email, password)
    except ValueError as e:
        return request.app.state.templates.TemplateResponse(
            "register.html",
            {"request": request, "error": str(e)},
        )

    return RedirectResponse("/login", status_code=status.HTTP_302_FOUND)


@router.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/login", status_code=status.HTTP_302_FOUND)
