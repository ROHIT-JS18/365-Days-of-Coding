# Given an integer array nums and a non-negative integer k, rotate the array to the left by k steps.

# Example 1:
# Input: nums = [1, 2, 3, 4, 5, 6], k = 2

# Output: nums = [3, 4, 5, 6, 1, 2]

# Explanation:

# rotate 1 step to the left: [2, 3, 4, 5, 6, 1]

# rotate 2 steps to the left: [3, 4, 5, 6, 1, 2]

class Solution:
    def rotateArray(self, nums, k: int) -> None:
        n = len(nums)
        k = k%n
        temp = []
        for i in range(k):
            temp.append(nums[i])
        
        for i in range(k,n):
            nums[i-k] = nums[i]
        j = 0
        for i in range(n-k,n):
            nums[i] = temp[j]
            j+=1
        return nums