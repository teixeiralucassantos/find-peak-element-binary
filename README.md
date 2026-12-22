# find-peak-element-binary

Finding a peak element - strictly greater than both neighbors,
with array edges treated as bordered by negative infinity - in
O(log n) time, built entirely from scratch via binary search.

## Decisions worth knowing

- **This works for *any* array, not just unimodal ones** - the
  array doesn't need to rise then fall exactly once; it can have
  multiple local peaks and valleys anywhere, and any one valid
  peak is an acceptable answer.
- **Following the upward slope at the midpoint always leads toward
  *some* peak**: comparing `numbers[mid]` to `numbers[mid + 1]`
  decides which half to keep - if the sequence is still rising
  going right, a peak must exist somewhere to the right (the left
  half including `mid` can be discarded entirely); symmetrically
  for a falling slope. This is guaranteed to terminate at a
  genuine local maximum because every finite sequence bordered by
  negative infinity on both ends must contain at least one.
- **Binary search works here with no sortedness assumption at
  all** - a point worth noting since binary search is usually
  associated with sorted data; the actual requirement is much
  weaker (just that one direction's slope reliably points toward
  a peak), which is what makes this technique applicable to a
  class of problems well beyond simple sorted-array search.

## Usage

```python
from find_peak_element_binary import find_peak_element

find_peak_element([1, 2, 3, 1])         # 2 (value 3 is a peak)
find_peak_element([1, 2, 1, 3, 5, 6, 4])  # 1 or 5 (both are valid peaks)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: an hourly-traffic
peak-detection scenario (with multiple local peaks, not a single
unimodal curve), edge-of-array peaks, a single-element array, and
300 random arrays validated directly against an independent peak-
validity check.

- `test_many_random_arrays_always_return_a_valid_peak_index` is
  the strongest available correctness check - since multiple valid
  answers can exist for the same input, this test validates the
  *returned index itself* rather than comparing against one
  specific expected value, confirming the binary search always
  converges to a genuine local maximum.

## Known limitations

- Requires `numbers` to be non-empty; an empty list is not
  handled (there is no peak to find in an empty sequence, and this
  implementation does not raise a specific error for that case).
- Assumes no two adjacent elements are equal (consistent with the
  "strictly greater than" peak definition); behavior with equal
  adjacent values is not explicitly defined or tested, since the
  problem as specified does not require handling that case.
