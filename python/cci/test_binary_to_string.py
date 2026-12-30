import runpy
import unittest
from pathlib import Path


bin_to_str = runpy.run_path(str(Path(__file__).with_name('5.2.binary_to_string.py')))['bin_to_str']


class BinaryFractionTests(unittest.TestCase):
    def test_exact_fractions(self):
        self.assertEqual(bin_to_str(0.5), '0.1')
        self.assertEqual(bin_to_str(0.625), '0.101')
        self.assertEqual(bin_to_str(0.125), '0.001')

    def test_length_includes_the_prefix(self):
        self.assertEqual(bin_to_str(2 ** -30), '0.' + '0' * 29 + '1')
        self.assertEqual(bin_to_str(2 ** -31), 'ERROR.')

    def test_inexact_or_out_of_range(self):
        for n in (0.12, 0.1, 0, 1, -0.5):
            with self.subTest(n=n):
                self.assertEqual(bin_to_str(n), 'ERROR.')


if __name__ == '__main__':
    unittest.main()
