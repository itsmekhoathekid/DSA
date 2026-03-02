# O(log(m) x log(n)) time | O(1) space
from typing import List

class Solution:
    
    def binary_search(self, nums, target):
        l = 0
        r = len(nums)
        while l<r:
            mid = (l+r)//2
            if nums[mid] <= target:
                l = mid +1
            else:
                r = mid
            
        return l-1
    
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        c_l = 0
        c_h = len(matrix)-1

        while c_l <= c_h:
            mid = (c_l + c_h) // 2
            idx = self.binary_search(matrix[mid], target)
            res = matrix[mid][idx]
            if res > target:
                c_h = mid -1
            elif res < target:
                c_l = mid + 1
            else:
                return True
            
        return False