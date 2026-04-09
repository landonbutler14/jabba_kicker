import pytest
from dessert import Order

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
