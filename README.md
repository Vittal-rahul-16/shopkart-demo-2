# ShopKart

A small order-processing service. It is the demo project for Gitchatbot.

Modules so far:

- shopkart/config.py: settings
- shopkart/db.py: SQLite setup
- shopkart/orders.py: order totals and lookups

## Setup

    python -m venv .venv
    source .venv/bin/activate
    pip install pytest
    pytest

## Modules

- shopkart/auth.py: registration and login (PBKDF2 password hashing)
- shopkart/payments.py: payment gateway client
- shopkart/checkout.py: pay_order flow
- shopkart/utils/http.py: HTTP helper with retries and exponential backoff
