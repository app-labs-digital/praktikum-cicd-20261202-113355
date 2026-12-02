import unittest
from app import tambah, kurang, kali, bagi

class TestKalkulator(unittest.TestCase):
    def test_tambah(self):
        self.assertEqual(tambah(5, 3), 8)

    def test_kurang(self):
        self.assertEqual(kurang(10, 4), 6)

    def test_kali(self):
        self.assertEqual(kali(4, 5), 20)

    def test_bagi(self):
        self.assertEqual(bagi(10, 2), 5)

if __name__ == "__main__":
    unittest.main()
