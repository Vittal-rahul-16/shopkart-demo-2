from shopkart.orders import calculate_total


def test_total_without_discount():
    items = [{"price": 100, "qty": 2}]
    assert calculate_total(items) == 236.0


def test_discount_total_is_rounded_to_paise():
    items = [{"price": 99.99, "qty": 3}]
    assert calculate_total(items, discount_percent=10) == 318.57
