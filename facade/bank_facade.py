from typing import Dict, Union, List
from core.bank_singleton import BankState
from factories.account_factory import AccountFactory
from factories.product_factory import ProductFactory
from exchange.exchange_strategy import ExchangeStrategy


class BankFacade:
    def __init__(self, 
                 bank_state: BankState, 
                 account_factory: AccountFactory, 
                 product_factory: ProductFactory, 
                 exchange_map: Dict[str, ExchangeStrategy]):
        
        self.bank = bank_state
        self.account_factory = account_factory
        self.product_factory = product_factory
        self.exchange_map = exchange_map

    def create_account(self, owner: str):
        if owner in self.bank.accounts:
            raise ValueError(f"Акаунт для '{owner}' вже існує!")
            
        self.bank.accounts[owner] = self.account_factory.create(owner)

    def deposit(self, owner: str, amount: float):
        account = self._get_account_safe(owner)
        account.deposit(amount)

    def take_credit(self, owner: str, amount: float):

        account = self._get_account_safe(owner)
        
        credit = self.product_factory.create_credit(amount)
        
        account.add_product(credit)
        
        account.deposit(amount)
        
        print(f"Кредит на суму {amount} успішно видано для {owner}.")

    def open_deposit(self, owner: str, amount: float):

        account = self._get_account_safe(owner)

        account.withdraw(amount)

        deposit_obj = self.product_factory.create_deposit(amount)
        account.add_product(deposit_obj)
        
        print(f"Депозит на суму {amount} успішно відкрито для {owner}.")

    def convert(self, amount: float, currency_code: str) -> float:

        if currency_code not in self.exchange_map:
            raise ValueError(f"Валюта {currency_code} не підтримується банком!")

        strategy = self.exchange_map[currency_code]

        converted_amount = strategy.convert(amount)

        final_amount = self.bank.apply_commission(converted_amount)
        
        return final_amount

    def get_account_info(self, owner: str) -> str:

        if owner not in self.bank.accounts:
            return "Акаунт не знайдено."
        return str(self.bank.accounts[owner])

    def _get_account_safe(self, owner: str):

        if owner not in self.bank.accounts:
            raise KeyError(f"Користувача '{owner}' не знайдено в базі банку!")
        return self.bank.accounts[owner]