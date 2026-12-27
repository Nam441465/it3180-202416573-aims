import unittest
from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title


class TestSearchTitle(unittest.TestCase):
    def test_search_case_insensitive(self):
        items = [
            DigitalVideoDisc("The Lion King", category="Animation"),
            DigitalVideoDisc("Star Wars", category="Science Fiction"),
        ]
        found = search_by_title(items, "lion")
        self.assertEqual([d.title for d in found], ["The Lion King"])


if __name__ == "__main__":
    unittest.main()
