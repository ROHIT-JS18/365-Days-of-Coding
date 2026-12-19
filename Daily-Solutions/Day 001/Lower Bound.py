# Given a sorted array of nums and an integer x, write a program to find the lower bound of x.

# The lower bound algorithm finds the first and smallest index in a sorted array where the value at that index is greater than or equal to a given key i.e. x.

# If no such index is found, return the size of the array.

# Example 1:
# Input : nums= [1,2,2,3], x = 2

# Output:1

# Explanation:

# Index 1 is the smallest index such that arr[1] >= x.

class Solution:
    def lowerBound(self, nums: list[int], x: int) :
        low = 0
        high = len(nums) - 1
        ans = len(nums)  # Default if no element >= x is found

        while low <= high:
            mid = low + (high - low) // 2

            if nums[mid] >= x:
                ans = mid       # Potential answer found
                high = mid - 1  # Look on the left for an earlier index
            else:
                low = mid + 1   # Look on the right

        return ans

# --- Example Usage ---
if __name__ == "__main__":
    sol = Solution()
    
    nums = [1, 2, 2, 3]
    x = 2
    print(sol.lowerBound(nums, x))  # Output: 1
