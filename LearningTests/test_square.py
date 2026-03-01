import square
import unittest

class testSquare(unittest.TestCase):
    def test_square(self):
        self.assertEqual(square.getSqure(4),16)

if __name__ == "__main__":
    unittest.main()