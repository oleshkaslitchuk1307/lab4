from abc import ABC, abstractmethod
from core.currency_multiton import Currency

class ExchangeStrategy(ABC):

    @abstractmethod
    def convert(self, amount: float) -> float:
        pass


class USDStrategy(ExchangeStrategy):
    def convert(self, amount: float) -> float:
        if amount < 0:
            raise ValueError("Сума для конвертації не може бути від'ємною!")

        currency = Currency._instances.get("USD")

        if not currency:
            raise ValueError("Помилка: Валюта 'USD' не була ініціалізована в системі (див. main.py)!")

        return amount * currency.rate


class EURStrategy(ExchangeStrategy):
    def convert(self, amount: float) -> float:
        if amount < 0:
            raise ValueError("Сума для конвертації не може бути від'ємною!")

        currency = Currency._instances.get("EUR")

        if not currency:
            raise ValueError("Помилка: Валюта 'EUR' не була ініціалізована в системі!")

        return amount * currency.rate