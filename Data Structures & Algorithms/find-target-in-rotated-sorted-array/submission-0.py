class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:                                  # was l != r
            mid = l + (r - l) // 2
            if nums[mid] == target:
                return mid

            if nums[l] <= nums[mid]:                   # left half is sorted
                if nums[l] <= target < nums[mid]:      # our original check, now with <=
                    r = mid - 1
                else:
                    l = mid + 1
            else:                                      # right half is sorted
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1
    
# when l < r then normal binary search
# 123456 t=4
# it1:
# l 0
# r 5
# m 2
# it2:
# l 3
# r 5
# m 4
# t=nums[m] exit

# 345612 t = 4
# it1:
# l = 0
# r = 5
# m = 2 
# nums[2] = 5, 4 is less 
# it2:
# l = 0
# r = 2
# m = 1, nums[1] = 4 exit



