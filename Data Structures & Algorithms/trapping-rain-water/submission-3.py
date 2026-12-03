class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) < 3:
            return 0
        l = 0
        r = len(height) - 1
        l_max = 0
        r_max = 0
        ans = 0
        while l < r:
            if l_max < height[l]:
                l_max = height[l]
                
            else:
                ans += l_max - height[l]
            
            if r_max < height[r]:
                r_max = height[r]
            else:
                ans += r_max - height[r]

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return ans