"""Order creation and lookup."""
from decimal import ROUND_HALF_UP, Decimal

from shopkart import config
from shopkart.db import get_connection

CENT = Decimal("0.01")


def calculate_total(items, discount_percent=0):
    subtotal = sum(Decimal(str(i["price"])) * i["qty"] for i in items)
    discounted = subtotal - subtotal * Decimal(str(discount_percent)) / 100
    tax = discounted * Decimal(str(config.TAX_RATE))
    return float((discounted + tax).quantize(CENT, rounding=ROUND_HALF_UP))


def create_order(user_id, items, discount_percent=0):
    total = calculate_total(items, discount_percent)
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO orders (user_id, total) VALUES (?, ?)", (user_id, total)
    )
    conn.commit()
    order_id = cur.lastrowid
    conn.close()
    return order_id


def get_order(order_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    conn.close()
    return dict(row) if row else None
