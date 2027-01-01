class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid 

        return nums[left]

# exmple 2
# it1: 
# left 0
# right 5
# mid 2

# it2:
# left 0
# right 2
# mid 1

# it3:
# l 2
# r 2
# m 2