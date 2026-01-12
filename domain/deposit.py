from domain.product import Product

class Deposit(Product):
    def calculate_profit(self) -> float:
        return self.amount * self.rate

    def get_total_payout(self) -> float:
        
        return self.amount + self.calculate_profit()

    def __repr__(self):
        return f"Deposit(amount={self.amount}, rate={self.rate:.2f})"