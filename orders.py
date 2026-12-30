"""ShopKart's orders, read from orders.json."""
import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path

ORDERS_FILE = Path(__file__).parent / "orders.json"


@dataclass
class Order:
    order_id: str
    customer: str
    item: str
    sku: str                    # the product's code in catalog.py
    ordered_on: date
    delivered_on: date | None   # None: not delivered yet
    final_sale: bool = False    # bought as final sale: no change-of-mind returns (damaged items still can be)


def load_orders(path=ORDERS_FILE):
    """All orders, by order number."""
    orders = {}
    for row in json.loads(Path(path).read_text()):
        delivered = row["delivered_on"]
        orders[row["order_id"]] = Order(
            order_id=row["order_id"],
            customer=row["customer"],
            item=row["item"],
            sku=row["sku"],
            ordered_on=date.fromisoformat(row["ordered_on"]),
            delivered_on=date.fromisoformat(delivered) if delivered else None,
            final_sale=row.get("final_sale", False),
        )
    return orders


def find_order(order_id):
    """One order, or None if there is no order with that number."""
    return load_orders().get(order_id)
