from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        st = 1
        en = max(piles)

        ans = max(piles)
        while st <= en:
            mid = (st + en)//2
            hour = 0
            for pile in piles:
                hour += ceil(pile/mid)
            
            if hour <= h:
                ans = min(ans, mid)
                en = mid - 1

            else:
                st = mid + 1
        
        return ans