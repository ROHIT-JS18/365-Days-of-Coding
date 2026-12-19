# Given a sorted array of nums consisting of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

# Example 1:
# Input: nums = [1, 3, 5, 6], target = 5

# Output: 2

# Explanation: The target value 5 is found at index 2 in the sorted array. Hence, the function returns 2.

class Solution:
    def searchInsert(self, nums: list[int], x: int) :
        low = 0
        high = len(nums) - 1
        ans = len(nums)  # Default if no element >= x is found

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] >= x:
                ans = mid       # Potential answer found
                high = mid - 1  # Look on the left for an earlier index
            else:
                low = mid + 1   # Look on the right

        return ans



