from domain.product import Product

class Credit(Product):
    def calculate_profit(self) -> float:

        return self.amount * self.rate

    def get_total_payment(self) -> float:

        return self.amount + self.calculate_profit()

    def __repr__(self):
        return f"Credit(amount={self.amount}, rate={self.rate:.2f})"