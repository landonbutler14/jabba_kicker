from money import Money
import unittest

class TestMoney(unittest.TestCase):
    def test_money_default(self)->None:
        m = Money()
        self.assertEqual(str(m), "$0.00")
    def test_normalize(self):
        m = Money(5, 1000)
        self.assertEqual(str(m), "$15.00")
if __name__ == "__main__":
    unittest.main()

