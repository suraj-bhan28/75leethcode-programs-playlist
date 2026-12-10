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


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([1, 2, 3, 4, 5], True),
        ([5, 4, 3, 2, 1], False),
        ([2, 1, 5, 0, 4, 6], True),
    ]
    for nums, expected in tests:
        result = sol.increasingTriplet(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} | input: {nums} | output: {result} | expected: {expected}")