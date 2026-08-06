class Cart:
    def __init__(self):
        self._items = {}
        self._discount_code = None  # Agregamos esta línea

    def add_item(self, isbn: str, quantity: int = 1):
        if isbn in self._items:
            self._items[isbn] += quantity
        else:
            self._items[isbn] = quantity

    def remove_item(self, isbn: str, quantity: int = None):
        if isbn in self._items:
            if quantity is None or self._items[isbn] <= quantity:
                del self._items[isbn]
            else:
                self._items[isbn] -= quantity

    def get_items(self):
        return self._items

    # Agregamos este método nuevo para guardar el cupón
    def apply_coupon(self, code: str):
        self._discount_code = code

    def get_total(self, inventory) -> float:
        total = 0.0
        for isbn, quantity in self._items.items():
            total += inventory.get_price(isbn) * quantity
            
        # Agregamos la lógica del descuento aquí, antes de retornar
        if self._discount_code == "DESCUENTO10":
            total = total * 0.90
            
        return total