from fastapi import APIRouter, Request
from app.services.store import products
from app.auth.dependencies import require_login

router = APIRouter()


@router.get("/")
def show_products(request: Request):
    return request.app.state.templates.TemplateResponse(
        "products.html",
        {
            "request": request,
            "products": products,
            "user": request.session.get("user"),
        },
    )


@router.post("/cart/add/{product_id}")
def add_to_cart(request: Request, product_id: int):
    if redirect := require_login(request):
        return redirect

    cart = request.session.setdefault("cart", [])
    product = next(p for p in products if p.id == product_id)
    cart.append(product.dict())

    request.session["cart"] = cart
    return {"status": "added"}


@router.get("/cart")
def show_cart(request: Request):
    if redirect := require_login(request):
        return redirect

    return request.app.state.templates.TemplateResponse(
        "cart.html",
        {
            "request": request,
            "items": request.session.get("cart", []),
            "user": request.session.get("user"),
        },
    )
