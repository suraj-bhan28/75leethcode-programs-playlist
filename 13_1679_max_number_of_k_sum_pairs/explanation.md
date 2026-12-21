# 1679. Max Number of K-Sum Pairs (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/max-number-of-k-sum-pairs/)

## 1. Problem Description

I am given an integer array `nums` and an integer `k`. In one operation, I pick two numbers from the array whose sum equals `k` and remove them. I have to return the **maximum number of operations** I can perform.

- `[1,2,3,4]`, `k = 5` → `2` (remove 1+4, then 2+3)
- `[3,1,3,4,3]`, `k = 6` → `1` (remove 3+3, then no pair is left)

Constraints: `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`, `1 <= k <= 10^9`.

## 2. How I Thought About It

- Looking at every pair would be `O(n²)`, which is too slow.
- If the array is **sorted**, I can use **two pointers**: `i` at the smallest number and `j` at the largest.
- I look at `total = nums[i] + nums[j]`:
  - If `total == k`, I found a pair. I count it and move both pointers inward.
  - If `total > k`, the sum is too big. The largest number cannot pair with anything bigger than `nums[i]`, so I move `j` left.
  - If `total < k`, the sum is too small, so I move `i` right to get a bigger number.
- I stop when the pointers meet. I never reuse a number, because both pointers move after a pair is counted.

## 3. My Solution

```python
class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        nums.sort()
        i = 0
        j = len(nums) - 1
        op = 0
        while i < j:
            total = nums[i] + nums[j]
            if total == k:
                op += 1
                i += 1
                j -= 1
            elif total > k:
                j -= 1
            else:
                i += 1

        return op
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `nums.sort()` | I sorted the array so the two pointers can work from both ends. |
| `i = 0`, `j = len(nums) - 1` | `i` points to the smallest, `j` to the largest. |
| `op = 0` | The number of pairs removed so far. |
| `while i < j` | I need two different elements. |
| `total = nums[i] + nums[j]` | The sum of the current pair. |
| `if total == k` | A valid pair. I counted it and moved both pointers so neither number is reused. |
| `elif total > k: j -= 1` | The sum is too large, so I dropped the largest number. |
| `else: i += 1` | The sum is too small, so I dropped the smallest number. |
| `return op` | The maximum number of operations. |

**Dry run 1:** `nums = [1,2,3,4]`, `k = 5`
- `i=0 (1), j=3 (4)`: total 5 → `op=1`, `i=1`, `j=2`
- `i=1 (2), j=2 (3)`: total 5 → `op=2`, `i=2`, `j=1`
- Loop ends. Result: `2`

**Dry run 2:** `nums = [3,1,3,4,3]`, `k = 6`
- Sorted: `[1,3,3,3,4]`
- `1+4=5 < 6` → `i=1`
- `3+4=7 > 6` → `j=3`
- `3+3=6` → `op=1`, `i=2`, `j=2`
- Loop ends. Result: `1`

## 5. Complexity

- **Time:** `O(n log n)`, because of the sort. The two pointer pass is `O(n)`.
- **Space:** `O(1)` extra, or `O(n)` depending on the sort. Note that `nums.sort()` **modifies the input list**.

## 6. Other Methods I Can Try

**Method 2: Hash map of counts (`O(n)`)**
```python
from collections import Counter

class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        count = Counter(nums)
        op = 0
        for x in list(count):
            y = k - x
            if y not in count:
                continue
            if x == y:
                op += count[x] // 2
            elif x < y:
                op += min(count[x], count[y])
        return op
```
For each number `x`, I look for its partner `k - x`. If the partner is the same number, I can make `count // 2` pairs. Otherwise I take the smaller of the two counts, and only handle `x < y` so I do not count a pair twice.

**Method 3: One pass with a dictionary**
```python
class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        seen = {}
        op = 0
        for x in nums:
            need = k - x
            if seen.get(need, 0) > 0:
                seen[need] -= 1
                op += 1
            else:
                seen[x] = seen.get(x, 0) + 1
        return op
```
I keep the unmatched numbers in a dictionary. When a number finds its partner already waiting, I make a pair and use up that partner.

**Method 4: Brute force**

Check every pair and mark used numbers. Time `O(n²)`, only useful for understanding the problem.

## 7. What I Learned
- Sorting turns a pair-finding problem into a two pointer problem.
- When the sum is too big I move the right pointer, and when it is too small I move the left one.
- A hash map gives an `O(n)` answer, but the two pointer version uses no extra space.