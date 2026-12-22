"""Finding a peak element - one strictly greater than both of its
neighbors, with the array's edges treated as bordered by negative
infinity - in O(log n) time, built from scratch via binary search:
following the upward slope at the midpoint always leads toward
*some* peak, even though the array overall may not be sorted or
unimodal at all."""

from __future__ import annotations

__all__ = ["find_peak_element"]


def find_peak_element(numbers: list[int]) -> int:
    """Returns the index of *a* peak element in `numbers` (any
    index strictly greater than both its neighbors; the first and
    last elements are peaks if they're greater than their single
    neighbor, since the array's edges are conceptually bordered by
    negative infinity). If multiple peaks exist, any one of them
    may be returned.

    At each midpoint, comparing it to its right neighbor decides
    which half to search: if `numbers[mid] < numbers[mid + 1]`,
    the sequence is still rising going right, so a peak must exist
    somewhere to the right (either `mid + 1` itself if it's a
    local peak, or further along if the rise continues) - the left
    half, including `mid`, can be discarded entirely. Symmetrically
    if the sequence is falling at `mid`, a peak must exist at `mid`
    or somewhere to its left. This works for *any* array, not just
    unimodal ones, because every finite sequence bordered by
    negative infinity on both ends must contain at least one local
    maximum somewhere, and following the upward slope is
    guaranteed to reach one.
    """
    left, right = 0, len(numbers) - 1

    while left < right:
        mid = (left + right) // 2
        if numbers[mid] < numbers[mid + 1]:
            left = mid + 1
        else:
            right = mid

    return left
