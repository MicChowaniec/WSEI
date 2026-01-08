from typing import List
from .product import Product


class Cart:
    def __init__(self) -> None:
        self.items: List[Product] = []

    def add_product(self, product: Product) -> None:
        self.items.append(product)

    def total_price(self) -> float:
        return sum(product.price for product in self.items)
