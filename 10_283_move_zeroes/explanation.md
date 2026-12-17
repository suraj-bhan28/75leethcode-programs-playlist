# 283. Move Zeroes (Easy)

🔗 [LeetCode Link](https://leetcode.com/problems/move-zeroes/)

## 1. Problem Description

I am given an integer array `nums`. I have to move all `0`s to the end while keeping the **relative order of the non-zero elements**. I must do it **in place**, without making a copy of the array, and I return nothing.

- `[0,1,0,3,12]` → `[1,3,12,0,0]`
- `[0]` → `[0]`

Constraints: `1 <= nums.length <= 10^4`, `-2^31 <= nums[i] <= 2^31 - 1`. A follow-up asks me to minimise the total number of operations.

## 2. How I Thought About It

- I need the non-zero numbers to stay in their original order, so I cannot just sort the array.
- I used **two pointers**. `i` scans the array, and `count` marks the position where the next non-zero number should go.
- Whenever `nums[i]` is not zero, I swap it with `nums[count]` and move `count` forward.
- Everything before `count` is always the non-zero numbers found so far, in order. The zeros get pushed behind it by the swaps.
- When the scan ends, all zeros are at the end.

## 3. My Solution

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[count] = nums[count], nums[i]
                count += 1
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `count = 0` | The write position for the next non-zero number. |
| `for i in range(len(nums))` | I scanned every element once. |
| `if nums[i] != 0` | I only act on non-zero numbers. |
| `nums[i], nums[count] = nums[count], nums[i]` | I swapped the non-zero number into the write position. The element that moves to `i` is a zero (or the same element if `i == count`). |
| `count += 1` | I moved the write position forward. |

If `i == count` (no zeros seen yet), the swap swaps an element with itself, so nothing changes. That is safe.

**Dry run:** `nums = [0,1,0,3,12]`
- `i=0`: value 0, skip. `count=0`
- `i=1`: value 1, swap with index 0 → `[1,0,0,3,12]`, `count=1`
- `i=2`: value 0, skip
- `i=3`: value 3, swap with index 1 → `[1,3,0,0,12]`, `count=2`
- `i=4`: value 12, swap with index 2 → `[1,3,12,0,0]`, `count=3`
- Result: `[1,3,12,0,0]`

**Dry run 2:** `nums = [0]`
- `i=0`: value 0, skip. Result: `[0]`

## 5. Complexity

- **Time:** `O(n)`. One pass.
- **Space:** `O(1)`. Only the `count` variable.

## 6. Other Methods I Can Try

**Method 2: Overwrite, then fill zeros**
```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        pos = 0
        for x in nums:
            if x != 0:
                nums[pos] = x
                pos += 1
        for i in range(pos, len(nums)):
            nums[i] = 0
```
It writes only when needed, so it does fewer writes than swapping. It is the best answer to the follow-up about minimising operations.

**Method 3: Swap only when needed**
```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        count = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                if i != count:
                    nums[i], nums[count] = nums[count], nums[i]
                count += 1
```
It avoids useless self-swaps when there are no zeros before `i`.

**Method 4: Extra list (not in place)**
```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        non_zero = [x for x in nums if x != 0]
        nums[:] = non_zero + [0] * (len(nums) - len(non_zero))
```
Short and readable, but it uses `O(n)` extra space, so it breaks the in-place requirement.

**Method 5: Bubble zeros to the end (slow)**

Repeatedly swap each zero with the element after it until all zeros are at the end. Time `O(n²)`, only useful for understanding the problem.

## 7. What I Learned
- The read and write pointer pattern works for moving or removing elements in place.
- The elements before `count` are always the finished non-zero part.
- Swapping keeps the order of non-zero numbers, and a fill-after approach reduces the number of writes.