# 643. Maximum Average Subarray I (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/maximum-average-subarray-i/)

## 1. Problem Description

I am given an integer array `nums` and an integer `k`. I have to find the contiguous subarray of length **exactly `k`** with the **maximum average**, and return that average. Answers within `10^-5` of the true value are accepted.

- `[1,12,-5,-6,50,3]`, `k = 4` → `12.75` (subarray `[12,-5,-6,50]`)
- `[5]`, `k = 1` → `5.0`

Constraints: `n == nums.length`, `1 <= k <= n <= 10^5`, `-10^4 <= nums[i] <= 10^4`.

## 2. How I Thought About It

- Since `k` is fixed, the subarray with the maximum average is the one with the maximum **sum**. I can divide by `k` once at the end.
- Recomputing the sum of every window from scratch would cost `O(n × k)`.
- Instead I used a **sliding window**. I compute the sum of the first `k` numbers once. Then, as the window moves one step right, I add the new number on the right and subtract the number that left on the left.
- I keep the largest window sum seen in `max_sum` and return `max_sum / k`.

## 3. My Solution

```python
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = sum(nums[:k])
        max_sum = window_sum

        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            max_sum = max(max_sum, window_sum)
        return max_sum / k
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `window_sum = sum(nums[:k])` | I computed the sum of the first window. |
| `max_sum = window_sum` | The first window is the best so far. |
| `for i in range(k, len(nums))` | `i` is the index of the new number entering the window. |
| `window_sum += nums[i] - nums[i - k]` | I added the new number and removed the one that left. `nums[i - k]` is the oldest number in the window. |
| `max_sum = max(max_sum, window_sum)` | I kept the best sum. |
| `return max_sum / k` | I converted the best sum into the average. |

I started `max_sum` with the first window's sum, not `0`, because all numbers can be negative and the true maximum could be below 0.

**Dry run 1:** `nums = [1,12,-5,-6,50,3]`, `k = 4`
- First window `[1,12,-5,-6]`: sum = 2, `max_sum = 2`
- `i=4`: add 50, remove 1 → sum = 51, `max_sum = 51`
- `i=5`: add 3, remove 12 → sum = 42, `max_sum` stays 51
- Result: `51 / 4 = 12.75`

**Dry run 2:** `nums = [5]`, `k = 1`
- First window sum = 5, the loop does not run
- Result: `5 / 1 = 5.0`

## 5. Complexity

- **Time:** `O(n)`. One pass for the first window and one pass for the rest.
- **Space:** `O(1)` extra. The slice `nums[:k]` creates a temporary list of size `k`, so strictly it is `O(k)` (see Method 2 to avoid it).

## 6. Other Methods I Can Try

**Method 2: Avoid the slice**
```python
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = 0
        for i in range(k):
            window_sum += nums[i]
        max_sum = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            max_sum = max(max_sum, window_sum)
        return max_sum / k
```
Same idea, but the first sum uses a loop, so no temporary list is created.

**Method 3: Prefix sums**
```python
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1] + x)
        best = max(prefix[i + k] - prefix[i] for i in range(len(nums) - k + 1))
        return best / k
```
The sum of any window is `prefix[i + k] - prefix[i]`. It uses `O(n)` extra space.

**Method 4: One loop sliding window**
```python
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum = 0
        max_sum = float('-inf')
        for i in range(len(nums)):
            window_sum += nums[i]
            if i >= k:
                window_sum -= nums[i - k]
            if i >= k - 1:
                max_sum = max(max_sum, window_sum)
        return max_sum / k
```
It builds and slides the window in a single loop, starting `max_sum` at negative infinity.

**Method 5: Brute force**

For every start index, sum `k` numbers. Time `O(n × k)`, which is too slow when both are large.

## 7. What I Learned
- For a fixed window size, the maximum average comes from the maximum sum, so I divide only once.
- A sliding window updates the sum in `O(1)` by adding one number and removing one.
- I must start `max_sum` from a real window sum, not `0`, so negative numbers work.