from dessert import Candy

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




