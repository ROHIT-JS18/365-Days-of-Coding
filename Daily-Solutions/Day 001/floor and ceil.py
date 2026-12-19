# Given a sorted array nums and an integer x. Find the floor and ceil of x in nums. The floor of x is the largest element in the array which is smaller than or equal to x. The ceiling of x is the smallest element in the array greater than or equal to x. If no floor or ceil exists, output -1.

# Example 1:
# Input : nums =[3, 4, 4, 7, 8, 10], x= 5

# Output: 4 7

# Explanation: The floor of 5 in the array is 4, and the ceiling of 5 in the array is 7.

class Solution:
    def getFloorAndCeil(self, nums: list[int], x: int) -> list[int]:
        floor = -1
        ceil = -1
        
        low = 0
        high = len(nums) - 1
        
        while low <= high:
            mid = (low + high) // 2
            
            if nums[mid] == x:
                # Exact match is both floor and ceil
                return [x, x]
            elif nums[mid] < x:
                floor = nums[mid]   # Potential floor found
                low = mid + 1       # Look right for a larger value <= x
            else:
                ceil = nums[mid]    # Potential ceil found
                high = mid - 1      # Look left for a smaller value >= x
                
        return [floor, ceil]

# --- Example Usage ---
if __name__ == "__main__":
    sol = Solution()
    
    # Example 1
    print(sol.getFloorAndCeil([3, 4, 4, 7, 8, 10], 5))  # Output: [4, 7]
    
    # Example 2
    print(sol.getFloorAndCeil([3, 4, 4, 7, 8, 10], 8))  # Output: [8, 8]
