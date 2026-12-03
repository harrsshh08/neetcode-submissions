class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pref = [1] * n
        suff = [1] * n

        st = 1
        en = n - 2

        pref[0] = 1
        suff[n-1] = 1

        for i in range(n-1):
            pref[st] = pref[st-1]*nums[i]
            suff[en] = suff[en+1]*nums[en+1]

            st += 1
            en -= 1
        res = []
        for i in range(n):
            res.append(pref[i] * suff[i])

        return res