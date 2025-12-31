import decimal
from typing import List
from models.product import Product


def extract_prices(products: List[Product]) -> List[decimal.Decimal]:
    return [x.get_price() for x in products]
