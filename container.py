from core.bank_singleton import BankState
from factories.account_factory import AccountFactory
from factories.product_factory import StandardProductFactory, GoldProductFactory
from exchange.exchange_strategy import USDStrategy, EURStrategy
from facade.bank_facade import BankFacade


class Container:
    def build(self) -> BankFacade:

        exchange_map = {
            "USD": USDStrategy(),
            "EUR": EURStrategy()
        }

        product_factory = StandardProductFactory()

        return BankFacade(
            bank_state=BankState(),          
            account_factory=AccountFactory(),
            product_factory=product_factory, 
            exchange_map=exchange_map        
        )