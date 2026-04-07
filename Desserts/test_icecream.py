from dessert import IceCream

def test_icecream():
    ice = IceCream()
    assert ice.name == ""
    assert ice.scoop_count == 0
    assert ice.price_per_scoop == 0.0
    ice2 = IceCream("Vanilla", 2, 1.5)
    assert ice2.name == "Vanilla"
    assert ice2.scoop_count == 2
    assert ice2.price_per_scoop == 1.5
    ice2.scoop_count = 4
    assert ice2.scoop_count == 4

def test_ice_cream_cost():
    ice_cream = IceCream("Chocolate", 4.0, 7.00)
    #Cost should be 28.00
    assert ice_cream.calculate_cost() == 28.00

def test_ice_cream_tax():
    ice_cream = IceCream("Chocolate", 4.0, 7.00)
    # Tax should be 28 * 0.07.25 so 2.030
    assert ice_cream.calculate_tax() == 2.03
def test_icecream_packaging():
    icecream = IceCream("Mint Chocolate Chip", 2, 0.89)
    assert icecream.packaging == "Bowl"







