class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict()

        for i in range(len(nums)):
            if nums[i] in seen:
                seen[nums[i]] += 1
            else:
                seen[nums[i]] = 1
        
        # print(seen)
        counter = [[] for _ in range(len(nums) + 1)]
        # print(counter)
        for key, value in seen.items():
            counter[value].append(key)
        
        # print(counter)

        en = len(nums)
        res = []
        for en in range(len(nums), 0, -1):      # outer: buckets from right to left
            for num in counter[en]:             # inner: every number in this bucket
                res.append(num)
                if len(res) == k:
                    return res