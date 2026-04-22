import pytest
from dessert import Cookie, Candy

def test_cookie():
    cookie = Cookie()
    assert cookie.name == ""
    assert cookie.quantity == 0
    assert cookie.price_per_dozen == 0.0
    cookie2 = Cookie("Chocolate Chip", 12, 6.0)
    assert cookie2.name == "Chocolate Chip"
    assert cookie2.quantity == 12
    assert cookie2.price_per_dozen == 6.0
    cookie2.quantity = 24
    assert cookie2.quantity == 24
def test_cookie_cost():
    cookie = Cookie("Chocolate Chip", 6, 3.99)
    assert cookie.calculate_cost() == 2.00

def test_cookie_tax():
    cookie = Cookie("Chocolate Chip", 6, 3.99)
    # tax on 2.00 = 0.145 → 0.15
    assert cookie.calculate_tax() == 0.14

def test_cookie_packaging():
    cookie = Cookie("Chocolate Chip", 6, 3.99)
    assert cookie.packaging == "Box"
def test_can_combine_true():
    c1 = Cookie("Chocolate Chip", 6, 5.99)
    c2 = Cookie("Chocolate Chip", 12, 5.99)
    assert c1.can_combine(c2) == True

def test_can_combine_false_diff_price():
    c1 = Cookie("Chocolate Chip", 6, 5.99)
    c2 = Cookie("Chocolate Chip", 6, 4.99)
    assert c1.can_combine(c2) == False

def test_can_combine_false_diff_name():
    c1 = Cookie("Chocolate Chip", 6, 5.99)
    c2 = Cookie("Sugar", 6, 5.99)
    assert c1.can_combine(c2) == False

def test_can_combine_false_not_cookie():
    c1 = Cookie("Chocolate Chip", 6, 5.99)
    candy = Candy("Gummy Bears", 0.5, 0.25)
    assert c1.can_combine(candy) == False

def test_combine_success():
    c1 = Cookie("Chocolate Chip", 6, 5.99)
    c2 = Cookie("Chocolate Chip", 12, 5.99)
    result = c1.combine(c2)
    assert result.quantity == 18

def test_combine_type_error():
    c1 = Cookie("Chocolate Chip", 6, 5.99)
    candy = Candy("Gummy Bears", 0.5, 0.25)
    with pytest.raises(TypeError):
        c1.combine(candy)
