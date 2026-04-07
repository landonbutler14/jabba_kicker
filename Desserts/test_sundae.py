from dessert import Sundae

def test_sundae():
    sundae = Sundae()
    assert sundae.name == ""
    assert sundae.scoop_count == 0
    assert sundae.price_per_scoop == 0.0
    assert sundae.topping_name == ""
    assert sundae.topping_price == 0.0
    sundae2 = Sundae("Pistachio", 2, 2.0, "Caramel", 1.25)
    assert sundae2.name == "Pistachio"
    assert sundae2.scoop_count == 2
    assert sundae2.price_per_scoop == 2.0
    assert sundae2.topping_name == "Caramel"
    assert sundae2.topping_price == 1.25
    sundae2.topping_name = "Hot Fudge"
    sundae2.topping_price = 1.50
    assert sundae2.topping_name == "Hot Fudge"
    assert sundae2.topping_price == 1.50

def test_sundae_cost():
    sundae = Sundae("Vanilla", 3, 0.69, "Hot Fudge", 1.29)
    assert sundae.calculate_cost() == 3.36

def test_sundae_tax():
    sundae = Sundae("Vanilla", 3, 0.69, "Hot Fudge", 1.29)
    assert sundae.calculate_tax() == 0.24 

def test_sundae_packaging():
    sundae = Sundae("Vanilla", 3, 0.69, "Hot Fudge", 1.29)
    assert sundae.packaging == "Boat"