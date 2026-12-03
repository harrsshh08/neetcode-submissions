class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = [0] * (2*len(nums))
        n = len(nums)
        for i in range(len(res)):
            if i < n:
                res[i] = nums[i]
            else:
                res[i] = nums[i-n]
        
        return res