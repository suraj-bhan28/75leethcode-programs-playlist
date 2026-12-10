# 238. Product of Array Except Self (Medium)

🔗 [LeetCode Link](https://leetcode.com/problems/product-of-array-except-self/)

## 1. Problem Description

I am given an integer array `nums`. I have to return an array `answer` where `answer[i]` is the product of all the elements of `nums` **except** `nums[i]`. I must do it in `O(n)` time and **without using division**.

- `[1,2,3,4]` → `[24,12,8,6]`
- `[-1,1,0,-3,3]` → `[0,0,9,0,0]`

Constraints: `2 <= nums.length <= 10^5`, `-30 <= nums[i] <= 30`, and the product of any prefix or suffix fits in a 32-bit integer.

## 2. How I Thought About It

- The product of everything except `nums[i]` equals **(product of everything to the left of i) × (product of everything to the right of i)**.
- Division is not allowed, and it would also break when the array contains a `0`.
- So I do two passes. In the first pass, left to right, I store in `res[i]` the product of all elements before `i`.
- In the second pass, right to left, I multiply `res[i]` by the product of all elements after `i`.
- I keep the running products in two variables, `prefix` and `suffix`, so I need no extra arrays besides the answer.

## 3. My Solution

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [1] * n

        # Prefix product pass
        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]

        # Suffix product pass
        suffix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]

        return res
```

## 4. Breakdown of My Code

| Line | What I did |
|------|------------|
| `res = [1] * n` | I made the answer array filled with 1s. |
| `prefix = 1` | The product of nothing is 1, so the first element has an empty left side. |
| `res[i] = prefix` | I stored the product of everything to the left of `i`. |
| `prefix *= nums[i]` | I added the current number **after** storing, so `nums[i]` is not counted in its own answer. |
| `suffix = 1` | The last element has an empty right side. |
| `for i in range(n - 1, -1, -1)` | I walked from right to left. |
| `res[i] *= suffix` | I multiplied the left product by the product of everything to the right. |
| `suffix *= nums[i]` | Again, I updated after using it. |

**Dry run:** `nums = [1,2,3,4]`

Prefix pass:
- `i=0`: `res[0]=1`, prefix=1
- `i=1`: `res[1]=1`, prefix=2
- `i=2`: `res[2]=2`, prefix=6
- `i=3`: `res[3]=6`, prefix=24
- `res = [1,1,2,6]`

Suffix pass:
- `i=3`: `res[3]=6*1=6`, suffix=4
- `i=2`: `res[2]=2*4=8`, suffix=12
- `i=1`: `res[1]=1*12=12`, suffix=24
- `i=0`: `res[0]=1*24=24`
- Result: `[24,12,8,6]`

## 5. Complexity

- **Time:** `O(n)`. Two passes.
- **Space:** `O(1)` extra, not counting the output array.

## 6. Other Methods I Can Try

**Method 2: Brute force (works, but too slow)**
```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = []
        for i in range(n):
            p = 1
            for j in range(n):
                if i != j:
                    p *= nums[j]
            res.append(p)
        return res
```
Time `O(n²)`, which fails the time limit on large input.

**Method 3: Separate prefix and suffix arrays**
```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]
        return [left[i] * right[i] for i in range(n)]
```
Easier to understand, but uses `O(n)` extra space. My solution is this idea with the space removed.

**Method 4: Total product with division (not allowed here)**

Take the product of all numbers and divide by `nums[i]`. This needs special handling when there are zeros: with one zero, only that position is non-zero, and with two or more zeros the whole answer is 0. It is good to know, but the problem forbids division.

## 7. What I Learned
- "Everything except me" can be split into "everything on my left" times "everything on my right".
- Updating the running product **after** storing it keeps the current element out of its own answer.
- I can reuse the output array to avoid extra space.