import unittest
from aims.cart import Cart
from aims.dvd import DigitalVideoDisc


class TestDiscount(unittest.TestCase):
    def test_discount_valid(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Book DVD", cost=100.0))
        self.assertAlmostEqual(cart.total_cost_with_discount(20), 80.0)

    def test_discount_out_of_range(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Book DVD", cost=100.0))
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(150)
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(-5)


if __name__ == "__main__":
    unittest.main()
