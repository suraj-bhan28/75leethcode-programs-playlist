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


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2, 6),
        ([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3, 10),
    ]
    for nums, k, expected in tests:
        result = sol.longestOnes(nums, k)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {nums}, k={k} | output: {result} | expected: {expected}")