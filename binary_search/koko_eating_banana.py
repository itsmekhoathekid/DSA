from typing import List

class Solution:
    def cal_hrs(self, piles, k):
        hrs = 0
        for pile in piles:
            hrs += (pile + k - 1) // k
        return hrs
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        if len(piles) == h:
            return max(piles)
        
        low  = 1
        high = max(piles) #11
        l_list = []
        while low <= high:

            mid = (low+high)//2
            if self.cal_hrs(piles, mid) > h: # 6 < 8
                low = mid + 1
            else:
                high = mid - 1

        return low
        








            
        