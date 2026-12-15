#!/usr/bin/env python3

class CashRegister:
    """Simulates a cash register for an e-commerce site."""

    def __init__(self, discount=0):
        self._discount = 0        # safe default if the given discount is invalid
        self.discount = discount  # runs through the setter below
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, discount):
        # Must be a whole number from 0 to 100 (a percentage off the total)
        if isinstance(discount, int) and 0 <= discount <= 100:
            self._discount = discount
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # Increase the total and record the item(s) and the transaction
        self.total = round(self.total + price * quantity, 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
            return
        # Take the discount percentage off the total
        self.total = round(self.total * (100 - self.discount) / 100, 2)
        # Show 800 instead of 800.00, but keep cents when there are any
        amount = f"{self.total:.2f}".rstrip("0").rstrip(".")
        print(f"After the discount, the total comes to ${amount}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        last = self.previous_transactions.pop()
        # Subtract the voided amount and remove its items
        self.total = round(self.total - last["price"] * last["quantity"], 2)
        for _ in range(last["quantity"]):
            self.items.pop()
