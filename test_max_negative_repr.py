from unittest import main, TestCase
from max_negative_repr import max_negative_repr


class TestMaxNegativeRepr(TestCase):

    def test_basic_case(self):
        self.assertEqual(
            max_negative_repr([100, 4, 1, -1, -4, -100]),
            100
        )

    def test_single_pair(self):
        self.assertEqual(
            max_negative_repr([100, 4, 1, 1, 4, 100, -1]),
            1
        )

    def test_no_pairs(self):
        self.assertEqual(
            max_negative_repr([100, 4, 1, 1, 4, 100, 1, -2]),
            -1
        )


    def test_only_positive(self):
        self.assertEqual(
            max_negative_repr([1, 2, 3]),
            -1
        )

    def test_only_negative(self):
        self.assertEqual(
            max_negative_repr([-1, -2, -3]),
            -1
        )


if __name__ == "__main__":
    main()