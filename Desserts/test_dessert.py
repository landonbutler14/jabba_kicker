from dessert import DessertItem, Candy, Cookie, IceCream, Sundae
# Testing the default values, then the provdied ones and then the abilty to update.
def test_tax_percent()->None:
    candy1 = Candy("Test Candy", 1.0, 2.0)
    assert candy1.tax_percent == 7.25

def test_calculate_tax():
    candy = Candy("Test Candy", 2.0, 3.0)  
    # cost =6
    # tax = 6*7.25% = 0.44
    assert candy.calculate_tax() == 0.43






    


    