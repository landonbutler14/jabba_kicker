import pytest
from dessert import Candy, Cookie

def test_candy():
    candy = Candy()
    assert candy.name == ""
    assert candy.candy_weight == 0
    assert candy.price_per_pound == 0.0
    candy2 = Candy("Gummy Bears", 2.5, 3.5)
    assert candy2.name == "Gummy Bears"
    assert candy2.candy_weight == 2.5
    assert candy2.price_per_pound == 3.5
    candy2.candy_weight = 4.0
    candy2.price_per_pound = 5.0
    assert candy2.candy_weight == 4.0
    assert candy2.price_per_pound == 5.0

def test_candy_cost():
    candy = Candy("Gummy Bears", 2.0, 3.0)
    assert candy.calculate_cost() == 6.00

def test_candy_tax():
    candy = Candy("Gummy Bears", 2.0, 3.0)
    assert candy.calculate_tax() == 0.43

def test_candy_packaging():
    candy = Candy("Gummy Bears",2.0,3.0)
    assert candy.packaging == "Bag"

def test_can_combine_true():
    c1 = Candy("Gummy Bears", 0.5, 0.25)
    c2 = Candy("Gummy Bears", 1.25, 0.25)
    assert c1.can_combine(c2) == True

def test_can_combine_false_diff_price():
    c1 = Candy("Gummy Bears", 0.5, 0.25)
    c2 = Candy("Gummy Bears", 0.5, 0.35)
    assert c1.can_combine(c2) == False

def test_can_combine_false_diff_name():
    c1 = Candy("Gummy Bears", 0.5, 0.25)
    c2 = Candy("Candy Corn", 0.5, 0.25)
    assert c1.can_combine(c2) == False

def test_can_combine_false_not_candy():
    c1 = Candy("Gummy Bears", 0.5, 0.25)
    ck = Cookie("Chocolate Chip", 12, 5.99)
    assert c1.can_combine(ck) == False

def test_combine_success():
    c1 = Candy("Gummy Bears", 0.5, 0.25)
    c2 = Candy("Gummy Bears", 1.25, 0.25)
    result = c1.combine(c2)
    assert result.candy_weight == 1.75

def test_combine_type_error():
    c1 = Candy("Gummy Bears", 0.5, 0.25)
    ck = Cookie("Chocolate Chip", 12, 5.99)
    with pytest.raises(TypeError):
        c1.combine(ck)


