"""ShopKart's catalogue: each product's name, price in rupees, and this week's sale tag on the shop page."""

PRODUCTS = {
    "PC-118": {"name": "Phone case", "price": 499, "on_sale": False},
    "HP-220": {"name": "Headphones", "price": 2499, "on_sale": False},
    "KU-305": {"name": "Cotton kurta", "price": 899, "on_sale": True},
    "WB-410": {"name": "Steel water bottle", "price": 650, "on_sale": True},
}


def price(sku):
    """Today's price of a product, in rupees."""
    return PRODUCTS[sku]["price"]


def on_sale(sku):
    """True if the product shows a sale tag on the shop page this week."""
    return PRODUCTS[sku]["on_sale"]
