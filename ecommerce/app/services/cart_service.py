from app.models.cart import Cart
from app.models.product import Product


class CartService:
    def __init__(self) -> None:
        self.cart = Cart()

    def add_to_cart(self, product: Product) -> None:
        self.cart.add_product(product)

    def get_total(self) -> float:
        return self.cart.total_price()
