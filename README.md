# Object Oriented Programming Lab - Cash Register

A Python class that simulates a cash register for an e-commerce site. It can add items, apply a percentage discount, and void the last transaction.

![Tests passing](screenshot.png)

## Features

### CashRegister
- Attributes: `discount`, `total`, `items`, `previous_transactions`
- `discount` is an optional integer from 0 to 100 (percent off the total); anything else prints `Not valid discount`
- `add_item(item, price, quantity=1)` adds to the total, records the item(s), and logs the transaction
- `apply_discount()` takes the discount percentage off the total, or prints `There is no discount to apply.`
- `void_last_transaction()` removes the last transaction from the total and items, or prints `There is no transaction to void.`

## Installation

```bash
git clone https://github.com/Evans324/oop-p2-cash-register-lab.git
cd oop-p2-cash-register-lab
pipenv install
pipenv shell
```

## Usage

```python
from cash_register import CashRegister

register = CashRegister(20)
register.add_item("macbook air", 1000)
register.apply_discount()   # After the discount, the total comes to $800.
register.void_last_transaction()
```

## Running the tests

```bash
pytest
```

## Author

Evans