import unittest

class FourBasicOpt:
    def add(self, x, y): return x + y
    def subtract(self, x, y): return x - y
    def multiply(self, x, y): return x * y
    def divide(self, x, y):
        if y == 0: raise ZeroDivisionError("division by zero")
        return x / y

class FourBasicOptTest(unittest.TestCase):
    def setUp(self): self.c = FourBasicOpt()
    def test_add(self):
        self.assertEqual(self.c.add(100, 10), 110)
        self.assertEqual(self.c.add(100, -10), 90)
    def test_subtract(self):
        self.assertEqual(self.c.subtract(100, 10), 90)
        self.assertEqual(self.c.subtract(100, -10), 110)
    def test_multiply(self):
        self.assertEqual(self.c.multiply(100, 10), 1000)
        self.assertEqual(self.c.multiply(100, 1), 100)
    def test_divide(self):
        self.assertAlmostEqual(self.c.divide(100, 10), 10.0, places=7)
    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.c.divide(1, 0)

if __name__ == "__main__":
    unittest.main()
