from typing import List
from .product import Product


class Order:
    def __init__(self, order_id: int, products: List[Product]) -> None:
        self.order_id = order_id
        self.products = products

    def total_price(self) -> float:
        return sum(product.price for product in self.products)
