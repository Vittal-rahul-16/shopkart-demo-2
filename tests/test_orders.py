from shopkart.orders import calculate_total


def test_total_without_discount():
    items = [{"price": 100, "qty": 2}]
    assert calculate_total(items) == 236.0
