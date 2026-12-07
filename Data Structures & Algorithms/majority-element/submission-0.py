class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        mp = defaultdict()
        n = len(nums)
        for num in nums:
            if num in mp:
                mp[num] += 1
            else:
                mp[num] = 1

        for key, value in mp.items():
            if value > n/2:
                return key 