"""Application settings."""
import os

DB_PATH = os.getenv("SHOPKART_DB", "shopkart.db")
TAX_RATE = 0.18
FREE_SHIPPING_ABOVE = 500
