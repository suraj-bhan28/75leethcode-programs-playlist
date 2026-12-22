# 1004. Max Consecutive Ones III (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/max-consecutive-ones-iii/)

## 1. Problem Description

I am given a binary array `nums` and an integer `k`. I can flip at most `k` zeros into ones. I have to return the **length of the longest subarray of all 1s** after the flips.

- `[1,1,1,0,0,0,1,1,1,1,0]`, `k = 2` → `6`
- `[0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1]`, `k = 3` → `10`

Constraints: `1 <= nums.length <= 10^5`, `nums[i]` is `0` or `1`, `0 <= k <= nums.length`.

## 2. How I Thought About It

- Flipping at most `k` zeros means I am looking for the **longest window that contains at most `k` zeros**. Every zero inside it can be flipped.
- The window size is not fixed, so I used a **variable size sliding window** with two pointers, `left` and `right`.
- I move `right` one step at a time. If `nums[right]` is `0`, I increase `count` (zeros in the window).
- If `count > k`, the window is invalid, so I move `left` forward until the count is back to `k`. When the element leaving is a zero, I decrease `count`.
- After the window is valid, I update the best length with `right - left + 1`.

## 3. My Solution

```python
class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxi = 0
        left = 0
        right = 0
        count = 0
        n = len(nums)
        while right < n:
            if nums[right] == 0:
                count += 1
            while count > k:
                if nums[left] == 0:
                    count -= 1
                left += 1
            maxi = max(maxi, right - left + 1)
            right += 1
        return maxi
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `maxi = 0` | The best window length so far. |
| `left = 0`, `right = 0` | The window boundaries. |
| `count = 0` | The number of zeros inside the window. |
| `while right < n` | I expanded the window one element at a time. |
| `if nums[right] == 0: count += 1` | A new zero entered the window. |
| `while count > k` | Too many zeros, so I shrank the window from the left. |
| `if nums[left] == 0: count -= 1` | If the element leaving is a zero, the zero count goes down. |
| `left += 1` | I moved the left boundary. |
| `maxi = max(maxi, right - left + 1)` | The window is valid now, so I compared its length with the best. |
| `right += 1` | I moved to the next element. |

**Dry run:** `nums = [1,1,1,0,0,0,1,1,1,1,0]`, `k = 2`
- `right=0..2`: ones, window length grows to 3
- `right=3`: zero, count=1, length 4
- `right=4`: zero, count=2, length 5
- `right=5`: zero, count=3 > 2, so shrink: `left` moves to 4 (removes the zero at index 3), count=2. Length 2
- `right=6..9`: ones, length grows to 6 (window `[0,0,1,1,1,1]`, indices 4 to 9)
- `right=10`: zero, count=3 > 2, shrink until the zero at index 4 leaves, then count=2. Length 6
- Best: `6`

## 5. Complexity

- **Time:** `O(n)`. Each pointer moves forward at most `n` times, so the total work is at most `2n`.
- **Space:** `O(1)`. Only a few variables.

## 6. Other Methods I Can Try

**Method 2: Non-shrinking window (a neat trick)**
```python
class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        zeros = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeros += 1
            if zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
        return len(nums) - left
```
The window never shrinks. It only slides when it is invalid. The final window size equals the maximum size ever reached.

**Method 3: Store the positions of zeros**
```python
class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        zeros = [-1] + [i for i, x in enumerate(nums) if x == 0] + [len(nums)]
        if len(zeros) - 2 <= k:
            return len(nums)
        best = 0
        for i in range(1, len(zeros) - k):
            best = max(best, zeros[i + k] - zeros[i - 1] - 1)
        return best
```
Keep the indices of all zeros. The longest valid window runs between two zeros that are `k + 1` apart in this list.

**Method 4: Brute force**

For every start, extend until more than `k` zeros are used. Time `O(n²)`, too slow.

## 7. What I Learned
- "At most `k` flips" really means "a window with at most `k` zeros".
- A variable window grows with `right` and shrinks with `left` whenever the rule is broken.
- Even though there is a `while` inside a `while`, each element enters and leaves the window once, so the time is `O(n)`.