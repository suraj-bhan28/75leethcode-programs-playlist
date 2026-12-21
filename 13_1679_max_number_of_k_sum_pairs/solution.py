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


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([1, 2, 3, 4], 5, 2),
        ([3, 1, 3, 4, 3], 6, 1),
    ]
    for nums, k, expected in tests:
        original = nums.copy()  # the solution sorts the list in place
        result = sol.maxOperations(nums, k)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {original}, k={k} | output: {result} | expected: {expected}")