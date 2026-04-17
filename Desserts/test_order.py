import pytest
from dessert import Order, Candy

def test_cash_payment():
    order = Order()
    order.set_pay_type("CASH")
    assert order.get_pay_type() == "CASH"

def test_card_payment():
    order = Order()
    order.set_pay_type("CARD")
    assert order.get_pay_type() == "CARD"

def test_phone_payment():
    order = Order()
    order.set_pay_type("PHONE")
    assert order.get_pay_type() == "PHONE"

def test_invalid_set_payment():
    order = Order()
    with pytest.raises(ValueError):
        order.set_pay_type("BITCOIN")

def test_invalid_get_payment():
    order = Order()
    order._pay_type = "INVALID"
    with pytest.raises(ValueError):
        order.get_pay_type()
def test_order_sort():
    order = Order()

    item1 = Candy("Cheap", 1.0, 1.0)   # cost = 1
    item2 = Candy("Expensive", 1.0, 5.0) # cost = 5

    order.add(item2)
    order.add(item1)

    order.sort()

    assert order.order[0] == item1
    assert order.order[1] == item2
