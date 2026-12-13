from product import Product


class Inventory:
    def __init__(self):
        self._products = {}

    def add(self, product):
        self._products[product.sku] = product

    def remove(self, sku):
        return self._products.pop(sku, None)

    def find(self, sku):
        return self._products.get(sku)

    def total_value(self):
        return sum(p.line_value for p in self._products.values())

    @property
    def products(self):
        return list(self._products.values())

    @classmethod
    def from_lines(cls, lines):
        inv = cls()
        for line in lines:
            inv.add(Product.from_csv_line(line))
        return inv
