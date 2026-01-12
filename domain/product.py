from abc import ABC, abstractmethod

class Product(ABC):

    def __init__(self, amount: float, rate: float):
        self.amount = amount
        self.rate = rate

    @property
    def amount(self) -> float:
        return self._amount

    @amount.setter
    def amount(self, value: float):
        if value <= 0:
            raise ValueError("Сума продукту має бути більше 0!")
        self._amount = value

    @property
    def rate(self) -> float:
        return self._rate

    @rate.setter
    def rate(self, value: float):
        if value < 0:
            raise ValueError("Відсоткова ставка не може бути від'ємною!")
        self._rate = value

    @abstractmethod
    def calculate_profit(self) -> float:
        pass