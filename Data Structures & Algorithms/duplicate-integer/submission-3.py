class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums = sorted(nums)
        # # print(nums)
        # for i in range(len(nums)-1):
        #     if nums[i] == nums[i+1]:
        #         return True
        
        # return False

        map = defaultdict()
        for i in range(len(nums)):
            if nums[i] in map:
                return True
            map[nums[i]] = 1

        return False