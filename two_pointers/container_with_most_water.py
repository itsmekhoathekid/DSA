from typing import List

class Solution:
    def cal_water(self, heights, r, l):
        return (r-l) * min(heights[l], heights[r])
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1 
        max_water = 0
        while l<r:
            cal_water = self.cal_water(heights,r,l)
            max_water = max(max_water, cal_water)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1


        return max_water
        # [2, 5, 3, 4, 7, 1]


