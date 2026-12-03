class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        mp = defaultdict()
        for i in range(len(s)):
            if s[i] in mp:
                mp[s[i]] += 1
            else:
                mp[s[i]] = 1

        for i in range(len(s)):
            if t[i] in mp:
                mp[t[i]] -= 1

        for key,value in mp.items():
            if value > 0:
                return False
        
        return True
            