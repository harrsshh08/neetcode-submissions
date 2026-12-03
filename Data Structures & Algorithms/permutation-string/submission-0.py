class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        seen = defaultdict()
        for i in range(len(s1)):
            if s1[i] in seen:
                seen[s1[i]] += 1
            else:
                seen[s1[i]] = 1

        for i in range(len(s2) - len(s1) + 1):
            count = seen.copy()
            print(s2[i])
            for j in range(len(s1)):
                if s2[i+j] in count:
                    count[s2[i+j]] -= 1
            print(count)
            if all(v == 0 for v in count.values()):
                return True

        return False 