from typing import List
class Solution:
    def findMin(self, nums: List[int]) -> int:
        # [3, 4, 5, 6, 7, 1 , 2]
        # z 
        # [2,3,1]

        if nums[0] <= nums[-1]:
            return nums[0]
        if nums[-1] <= nums[0] and nums[-1] <= nums[-2]:
            return nums[-1]

        l = 0
        r = len(nums)-1
        while l<=r:
            print("low", l)
            print("high", r)
            
            mid = (l+r)//2
            print("mid", mid)

            if nums[mid-1] > nums[mid] and nums[mid+1] > nums[mid]:
                return nums[mid]
            elif nums[r] < nums[mid]:
                l = mid+1
            else:
                r = mid 
            

            
