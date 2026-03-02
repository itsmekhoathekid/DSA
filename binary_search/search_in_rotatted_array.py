from typing import List

class Solution:
    def find_min(self, nums):
        if nums[0] <= nums[-1]:
            return 0
        if nums[-1] <= nums[0] and nums[-1] <= nums[-2]:
            return len(nums)-1
        l = 0
        r = len(nums)-1
        while l<=r:
            mid = (l+r)//2
            if nums[mid-1] > nums[mid] and nums[mid+1] > nums[mid]:
                return mid
            elif nums[r] < nums[mid]:
                l = mid+1
            else:
                r = mid-1 
    def binary_search(self, nums, target, l, r):
        while l<=r:
            mid = (l+r)//2
            if nums[mid] < target:
                l = mid + 1
            elif nums[mid] > target:
                r = mid - 1
            else:
                return mid
        return -1
    def search(self, nums: List[int], target: int) -> int:
        # [5,6,7,8,1,2,3], find 2, find 6
        if nums[-1] == target:
            return len(nums)-1
        if nums[0] == target:
            return 0

        if nums[0] != target and len(nums) == 1:
            return -1
        min_idx = self.find_min(nums)
        if target == nums[min_idx]:
            return min_idx
        
        if target > nums[min_idx-1]:
            return -1 

        if target > nums[0]:
            if nums[-1] > target:
                l = 0
                r = len(nums)-1
                return self.binary_search(nums,target,l,r)
            else:
                l = 0
                r = min_idx - 1
                return self.binary_search(nums,target,l,r)
        else:
            l = min_idx + 1
            r = len(nums)-1
            return self.binary_search(nums,target,l,r)


        

























