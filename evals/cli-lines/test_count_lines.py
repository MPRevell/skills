import unittest

from count_lines import count_lines


class CountTests(unittest.TestCase):
    def test_two_lines(self):
        self.assertEqual(count_lines("one\ntwo\n"), 2)
