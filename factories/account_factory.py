from domain.account import Account

class AccountFactory:
    
    def create(self, owner: str) -> Account:

        if not owner or not owner.strip():
            raise ValueError("Ім'я власника не може бути порожнім!")

        return Account(owner.strip())