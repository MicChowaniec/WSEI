from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse

from app.services.store import products
from app.models.product import Product
from app.auth.dependencies import require_admin

router = APIRouter(prefix="/admin")


@router.get("")
def admin_panel(request: Request):
    if redirect := require_admin(request):
        return redirect

    return request.app.state.templates.TemplateResponse(
        "admin.html",
        {
            "request": request,
            "products": products,
            "user": request.session.get("user"),
        },
    )


@router.post("/add")
def add_product(request: Request, name: str = Form(...), price: float = Form(...)):
    if redirect := require_admin(request):
        return redirect

    products.append(
        Product(id=len(products) + 1, name=name, price=price)
    )
    return RedirectResponse("/admin", status_code=302)


@router.post("/delete/{product_id}")
def delete_product(request: Request, product_id: int):
    if redirect := require_admin(request):
        return redirect

    products[:] = [p for p in products if p.id != product_id]
    return RedirectResponse("/admin", status_code=302)
