"""In-memory medicine stock."""


class Pharmacy:
    def __init__(self):
        self.stock = {}

    def add(self, medicine, quantity):
        if not medicine or quantity <= 0:
            raise ValueError("medicine and positive quantity are required")
        self.stock[medicine] = self.stock.get(medicine, 0) + quantity

    def dispense(self, medicine, quantity):
        if quantity <= 0 or self.stock.get(medicine, 0) < quantity:
            raise ValueError("invalid quantity or insufficient stock")
        self.stock[medicine] -= quantity
