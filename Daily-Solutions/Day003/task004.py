# Given an integer array nums, rotate the array to the left by one.

# Note: There is no need to return anything, just modify the given array.

# Example 1:
# Input: nums = [1, 2, 3, 4, 5]

# Output: [2, 3, 4, 5, 1]

# Explanation:

# Initially, nums = [1, 2, 3, 4, 5]

# Rotating once to left -> nums = [2, 3, 4, 5, 1]

class Solution:
    def rotateArrayByOne(self, nums):
        if not nums:
            return
        first = nums[0]
        for i in range(1, len(nums)):
            nums[i - 1] = nums[i]
        nums[-1] = first