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


if __name__ == "__main__":
    sol = Solution()
    tests = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
    ]
    for nums, expected in tests:
        original = nums.copy()  # the solution edits the list in place
        sol.moveZeroes(nums)
        status = "PASS" if nums == expected else "FAIL"
        print(f"{status} | input: {original} | output: {nums} | expected: {expected}")