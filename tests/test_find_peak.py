import random

from find_peak_element_binary import find_peak_element


def _is_peak(numbers, index):
    left_ok = index == 0 or numbers[index] > numbers[index - 1]
    right_ok = index == len(numbers) - 1 or numbers[index] > numbers[index + 1]
    return left_ok and right_ok


class TestFindPeakElement:
    def test_a_single_peak_in_the_middle(self):
        result = find_peak_element([1, 2, 3, 1])
        assert _is_peak([1, 2, 3, 1], result)

    def test_multiple_possible_peaks(self):
        numbers = [1, 2, 1, 3, 5, 6, 4]
        result = find_peak_element(numbers)
        assert _is_peak(numbers, result)

    def test_a_single_element_is_its_own_peak(self):
        assert find_peak_element([1]) == 0

    def test_a_strictly_increasing_pair(self):
        result = find_peak_element([1, 2])
        assert _is_peak([1, 2], result)

    def test_a_strictly_decreasing_pair(self):
        result = find_peak_element([2, 1])
        assert _is_peak([2, 1], result)


class TestRandomStressAgainstAnIndependentValidityCheck:
    def test_many_random_arrays_always_return_a_valid_peak_index(self):
        """The core correctness property: for any array with no
        adjacent equal values, the index returned must actually
        be a peak - strictly greater than both of its neighbors
        (or its single neighbor at either edge) - confirming the
        "follow the upward slope" binary search correctly
        converges to a local maximum for arrays of any shape, not
        just the classic unimodal case."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(1, 20)
            numbers = [rng.randint(0, 100) for _ in range(n)]
            while any(numbers[i] == numbers[i + 1] for i in range(n - 1)):
                numbers = [rng.randint(0, 100) for _ in range(n)]
            index = find_peak_element(numbers)
            assert _is_peak(numbers, index)
