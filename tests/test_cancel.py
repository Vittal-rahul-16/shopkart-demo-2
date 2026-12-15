import pytest

from shopkart import config, db, orders


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", str(tmp_path / "test.db"))
    db.init_db()


def test_cancel_new_order():
    order_id = orders.create_order(1, [{"price": 10, "qty": 1}])
    orders.cancel_order(order_id)
    assert orders.get_order(order_id)["status"] == "cancelled"
