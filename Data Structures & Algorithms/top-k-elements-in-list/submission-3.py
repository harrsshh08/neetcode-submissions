class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict()

        for i in range(len(nums)):
            if nums[i] in mp:
                mp[nums[i]] += 1
            else:
                mp[nums[i]] = 1
            
        # print(mp)
        count = []
        for key, values in mp.items():
            count.append([values,key])
        
        count.sort()
        # print(count)
        res = []
        while k:
            res.append(count.pop()[1])
            k -= 1
        
        return res