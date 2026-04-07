from dessert import Cookie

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

