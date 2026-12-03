class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(nums)):
            target = 0 - nums[i]
            remaining = nums[:i] + nums[i+1:]

            triplet = self.twoSum(nums[i],remaining, target)
            if len(triplet) == 0:
                continue
            res.append(triplet)
        
        if len(res) != 0:
            # print(res)
            unique_tuples = {tuple(sorted(sublist)) for group in res for sublist in group}
            result = [list(t) for t in unique_tuples]
            return result
        else: 
            return []
    
    def twoSum(self,curr: int, nums: list[int], target: int) -> List[int]:
        mp = defaultdict()
        res = []
        for i in range(len(nums)):
            if target - nums[i] in mp:
                # print([target-nums[i], nums[i]])
                res.append([target-nums[i], nums[i], curr])
            
            mp[nums[i]] = 1

        return res
