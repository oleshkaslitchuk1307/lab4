from typing import List, Union
from domain.product import Product

class Account:
    def __init__(self, owner: str):
        self.owner = owner
        self._balance = 0.0
        self.products: List[Product] = []

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Сума поповнення має бути додатною!")
        self._balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Сума зняття має бути додатною!")
        if amount > self._balance:
            raise ValueError("Недостатньо коштів на рахунку!")
        self._balance -= amount

    def add_product(self, product: Product):
        
        self.products.append(product)
        print(f"Продукт {type(product).__name__} успішно додано до акаунта {self.owner}")

    def __repr__(self):
        return f"Account(owner='{self.owner}', balance={self.balance}, products_count={len(self.products)})"