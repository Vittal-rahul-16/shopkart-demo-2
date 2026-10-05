"""Order creation and lookup."""
from shopkart import config
from shopkart.db import get_connection


def calculate_total(items, discount_percent=0):
    subtotal = sum(i["price"] * i["qty"] for i in items)
    discounted = subtotal - subtotal * discount_percent / 100
    tax = discounted * config.TAX_RATE
    return round(discounted + tax, 2)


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
