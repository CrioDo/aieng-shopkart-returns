# shopkart_returns

A tiny class repository for AIENG-204, Session 8. Everything in it is made up for class: ShopKart, its customers and
its orders.

ShopKart's rule: an item can be returned within 10 days of delivery. A final-sale item (marked on the order, as the
terms the customer bought under) can't be returned because the customer changed their mind, but if it arrives
damaged it can still be returned within 10 days of delivery, like any other item.

| File | What it does |
|---|---|
| `orders.py`, `orders.json` | the orders, read from a JSON file |
| `catalog.py` | each product's price, and this week's sale tag on the shop page |
| `returns.py` | the return rule: `can_return(order, today)` |
| `messages.py` | the text a customer reads about a return |
| `tests/` | the tests, run with pytest |

Run the tests (Python 3.10 or newer, with pytest):

```bash
python -m pytest -q
```

One test fails on purpose: Asha's return (order 48213). Tonight, fix it with your own coding agent: ask it for a plan
first, let it run the tests, and read the diff before you accept it.

Every pull request runs the tests on GitHub (`.github/workflows/tests.yml`).
