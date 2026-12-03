class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Brute Force:
        # for i in range(len(nums)-1):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        mp = defaultdict()

        for i in range(len(nums)):
            if target - nums[i] in mp:
                return [mp[target - nums[i]],i]
            
            else:
                mp[nums[i]] = i