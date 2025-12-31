import decimal


class Product:
    def __init__(self, name: str, category: str, price: decimal.Decimal) -> None:
        self.name = name
        self.category = category
        self.price = price
        self.sale = 0

    def edit_category(self, new_category: str) -> None:
        self.category = new_category

    def edit_price(self, new_price: decimal.Decimal) -> None:
        self.price = new_price

    def set_sale(self, sale: int) -> None:
        self.sale = sale

    def cancel_sale(self) -> None:
        self.sale = 0

    def get_price(self) -> decimal.Decimal:
        return self.price - self.sale * self.price / 100

    def __repr__(self) -> str:
        return f'''{self.name} {self.category} {str(self.get_price())} руб'''