import unittest

from main import add_to_order, calculate_total, InvalidQuantityError


class TestHighlandsPOS(unittest.TestCase):
    """Unit tests for Highlands Mini POS."""

    def test_calculate_total(self):
        """Test calculate total price correctly."""
        mock_order = [
            {
                "code": "P1",
                "name": "Phin Sữa Đá",
                "price": 35000,
                "quantity": 2,
            },
            {
                "code": "F1",
                "name": "Freeze Trà Xanh",
                "price": 55000,
                "quantity": 1,
            },
        ]

        result = calculate_total(mock_order)

        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        """Test add_to_order raises error with invalid quantity."""
        order = []

        with self.assertRaises(InvalidQuantityError):
            add_to_order(order, "T1", -1)


if __name__ == "__main__":
    unittest.main()