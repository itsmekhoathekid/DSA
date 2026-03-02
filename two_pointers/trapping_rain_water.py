# O(n^2) time | O(1) space
 
class Solution:
    def cal_water(self, height, l, r, i):
        # print(l, r, i, min(height[l], height[r]) - height[i])
        return min(height[l], height[r]) - height[i]
    def trap(self, height: List[int]) -> int:
        total = 0
        for i in range(1, len(height)):
            l = i-1
            r = len(height) - 1
            max_water = 0
            while l<r:
                water = self.cal_water(height, l,r,i)
                
                max_water = max(max_water, water)
                if height[l] < height[r] and l-1>=0:
                    l-=1
                else:
                    r-=1
            # print("max_water", max_water)
            total += max_water
        return total

# O(n) time | O(n) space

class Solution:
    def prefix_max(self, height, decision = "left"):
        n = len(height)
        max_left = [0] * n
    
        if decision == 'left':
            max_l = 0
            for i in range(n):
                max_l = max(height[i], max_l)
                max_left[i] = max_l
        else:
            max_l = 0
            for i in range(n-1, 0, -1):
                max_l = max(height[i], max_l)
                max_left[i] = max_l
        return max_left
    def trap(self, height: List[int]) -> int:
        max_left = self.prefix_max(height, 'left')
        max_right = self.prefix_max(height, 'right')
        result = [0] * len(height)
        for i in range(len(height)):
            result[i] = max(min(max_left[i], max_right[i]) - height[i], result[i])
        return sum(result)





