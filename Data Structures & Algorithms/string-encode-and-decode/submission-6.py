class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for i in range(len(strs)):
            if len(strs[i]) == 0:
                encoded += "0,"
            else:
                encoded += str(len(strs[i])) + ","

        encoded += "#"

        for s in strs:
            encoded += s
        return encoded
    def decode(self, s: str) -> List[str]:
        res = []
        st = 0

        while s[st] != '#':
            st += 1
        
        st += 1
        lengths = s[: st-1].split(',')[: -1]

        for i in lengths:
            en = int(i)
            res.append(s[st:st + en])
            st += en
        return res




