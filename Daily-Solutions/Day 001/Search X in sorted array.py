# Given a sorted array of integers nums with 0-based indexing, find the index of a specified target integer. If the target is found in the array, return its index. If the target is not found, return -1.

# Example 1:
# Input: nums = [-1,0,3,5,9,12], target = 9

# Output: 4

# Explanation: The target integer 9 exists in nums and its index is 4

# Example 2:
# Input: nums = [-1,0,3,5,9,12], target = 2

# Output: -1

# Explanation: The target integer 2 does not exist in nums so return -1

class Solution:
    def search(self, nums, target):
        low = 0 
        high = len(nums)-1
        
        while low<=high:
            mid = (low+high)//2
            if nums[mid]== target:
                return mid
            elif nums[mid] < target:
                low = mid + 1       
            else:
                high = mid - 1 
        return -1

        
if __name__ == "__main__":
    sol = Solution()
    sol.search([-1,0,3,5,9,12], 2)