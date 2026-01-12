from abc import ABC, abstractmethod
from domain.product import Product
from domain.credit import Credit
from domain.deposit import Deposit

class ProductFactory(ABC):

    @abstractmethod
    def create_credit(self, amount: float) -> Product:
        pass

    @abstractmethod
    def create_deposit(self, amount: float) -> Product:
        pass


class StandardProductFactory(ProductFactory):

    def create_credit(self, amount: float) -> Product:
        return Credit(amount, 0.15)

    def create_deposit(self, amount: float) -> Product:
        return Deposit(amount, 0.05)


class GoldProductFactory(ProductFactory):

    def create_credit(self, amount: float) -> Product:
        return Credit(amount, 0.10)

    def create_deposit(self, amount: float) -> Product:
        return Deposit(amount, 0.08)