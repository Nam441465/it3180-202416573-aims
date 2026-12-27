import unittest
from aims.cart import Cart, MAX_NUMBERS_ORDERED
from aims.dvd import DigitalVideoDisc


class TestCart(unittest.TestCase):
    def test_add_dvd_until_full(self):
        cart = Cart()
        for i in range(MAX_NUMBERS_ORDERED):
            self.assertTrue(cart.add_dvd(DigitalVideoDisc(f"DVD {i}", cost=10.0)))
        self.assertFalse(cart.add_dvd(DigitalVideoDisc("DVD 21", cost=10.0)))
        self.assertEqual(len(cart.items), MAX_NUMBERS_ORDERED)

    def test_total_cost(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("A", cost=10.5))
        cart.add_dvd(DigitalVideoDisc("B", cost=19.5))
        self.assertAlmostEqual(cart.total_cost(), 30.0)


    def test_sort_cart(self):
        cart = Cart()
        cart.add_dvd(DigitalVideoDisc("Star Wars", cost=24.95))
        cart.add_dvd(DigitalVideoDisc("Aladdin", cost=18.99))
        cart.add_dvd(DigitalVideoDisc("The Lion King", cost=19.95))
        self.assertEqual([d.title for d in cart.sort_by_title()], ["Aladdin", "Star Wars", "The Lion King"])
        self.assertEqual([d.title for d in cart.sort_by_cost()], ["Star Wars", "The Lion King", "Aladdin"])


if __name__ == "__main__":
    unittest.main()
