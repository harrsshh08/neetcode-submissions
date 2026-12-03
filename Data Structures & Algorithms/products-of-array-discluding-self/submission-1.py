class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1]*len(nums)
        suff = [1]*len(nums)
        st = 0
        en = len(nums) - 1

        for i in range(len(nums)):
            if i == 0:
                st += 1
                en -= 1
            else:
                pref[st] = pref[st-1]*nums[st-1]
                suff[en] = suff[en+1]*nums[en+1]
                st += 1
                en -= 1
        res = []
        for i in range(len(nums)):
            res.append(pref[i] * suff[i])

        return res
