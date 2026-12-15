"""Checkout flow: charge the customer and update the order."""
from shopkart import orders, payments
from shopkart.db import get_connection


def pay_order(order_id, card_token):
    order = orders.get_order(order_id)
    if order is None:
        raise ValueError("order not found")
    result = payments.charge(order_id, order["total"], card_token)
    status = "paid" if result.get("status") == "ok" else "payment_failed"
    conn = get_connection()
    conn.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
    conn.commit()
    conn.close()
    return status
