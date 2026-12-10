# 334. Increasing Triplet Subsequence (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/increasing-triplet-subsequence/)

## 1. Problem Description

I am given an integer array `nums`. I have to return `True` if there exist three indices `i < j < k` such that `nums[i] < nums[j] < nums[k]`. Otherwise I return `False`.

- `[1,2,3,4,5]` → `true`
- `[5,4,3,2,1]` → `false`
- `[2,1,5,0,4,6]` → `true` (for example 0, 4, 6)

Constraints: `1 <= nums.length <= 5 * 10^5`, `-2^31 <= nums[i] <= 2^31 - 1`. A follow-up asks for `O(n)` time and `O(1)` space.

## 2. How I Thought About It

- Checking every triple would be `O(n³)`, far too slow.
- Instead I keep track of the **smallest values seen so far** as I scan once:
  - `first`: the smallest number seen.
  - `second`: the smallest number that has a smaller number before it (the end of an increasing pair).
- For each number `ele`:
  - If `ele <= first`, it becomes the new `first`.
  - Else if `ele <= second`, it becomes the new `second`. Now I know a pair `first < second` exists.
  - Else `ele` is bigger than both, so `first < second < ele` is an increasing triplet and I return `True`.
- I used `>=` in the comparisons so equal numbers do not count as increasing, since the problem needs strictly increasing values.

## 3. My Solution

```python
class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = float('inf')
        second = float('inf')
        third = float('inf')
        for i in range(len(nums)):
            ele = nums[i]
            if first >= ele:
                first = ele
            elif second >= ele:
                second = ele
            elif third >= ele:
                third = ele
                return True
        return False
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `first = second = third = float('inf')` | I started all three at infinity, so any real number is smaller. |
| `if first >= ele: first = ele` | I kept the smallest value seen so far. |
| `elif second >= ele: second = ele` | `ele` is bigger than `first`, so I have a pair. I kept the smallest possible end of a pair. |
| `elif third >= ele: ... return True` | `ele` is bigger than both `first` and `second`, so a triplet exists. |
| `return False` | I finished the array without finding a triplet. |

`third` is always `inf` when the code reaches that branch, so `third >= ele` is always true. That means the `third` variable is not really needed, and I can simply `return True` in the `else` branch (see Method 2).

**Dry run 1:** `nums = [2,1,5,0,4,6]`
- `2`: first = 2
- `1`: 1 <= first, so first = 1
- `5`: bigger than first, second = 5
- `0`: first = 0
- `4`: bigger than first, 4 <= second, so second = 4 (a better, smaller pair end)
- `6`: bigger than first (0) and second (4) → return `True`

**Dry run 2:** `nums = [5,4,3,2,1]`
- Each number is smaller than or equal to `first`, so `first` keeps shrinking and `second` never gets set.
- Loop ends → `False`

**Dry run 3 (duplicates):** `nums = [1,1,-2,6]`
- `1`: first = 1
- `1`: equal to first, so first = 1 (equal values don't count as increasing)
- `-2`: first = -2
- `6`: second = 6
- Loop ends → `False`

**A point that confused me at first:** after `first` is updated to a smaller number, `second` may come from before it, so `first` and `second` may not be in the right order in the array. This is still correct. When `second` was set, a smaller number existed before it, and that pair is still valid. So a later bigger number still proves a real triplet.

## 5. Complexity

- **Time:** `O(n)`. One pass.
- **Space:** `O(1)`. Only a few variables.

## 6. Other Methods I Can Try

**Method 2: Cleaner version with two variables**
```python
class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = second = float('inf')
        for ele in nums:
            if ele <= first:
                first = ele
            elif ele <= second:
                second = ele
            else:
                return True
        return False
```
Same logic as mine, without the unnecessary `third`.

**Method 3: Prefix minimum and suffix maximum arrays**
```python
class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        n = len(nums)
        if n < 3:
            return False
        left_min = [0] * n
        right_max = [0] * n
        left_min[0] = nums[0]
        for i in range(1, n):
            left_min[i] = min(left_min[i - 1], nums[i])
        right_max[n - 1] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], nums[i])
        for j in range(1, n - 1):
            if left_min[j - 1] < nums[j] < right_max[j + 1]:
                return True
        return False
```
For each middle element `j`, I check that a smaller number exists on its left and a bigger one on its right. Time `O(n)`, Space `O(n)`.

**Method 4: Longest increasing subsequence with binary search**
```python
from bisect import bisect_left

class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        tails = []
        for x in nums:
            pos = bisect_left(tails, x)
            if pos == len(tails):
                tails.append(x)
            else:
                tails[pos] = x
            if len(tails) >= 3:
                return True
        return False
```
This is the standard way to find the longest increasing subsequence in `O(n log n)`. My solution is the same idea with `tails` limited to size 2.

**Method 5: Brute force**

Three nested loops checking `i < j < k` and `nums[i] < nums[j] < nums[k]`. Time `O(n³)`, only useful for understanding the problem.

## 7. What I Learned
- I do not need to find the actual triplet, only to prove that one exists.
- Keeping the smallest possible "first" and "second" gives the best chance for a later number to complete the triplet.
- Equal numbers do not count, so I use `<=` when updating.
- This is the same idea as the longest increasing subsequence, with the answer capped at length 3.