class Solution:

    def encode(self, strs: List[str]) -> str:
        s1 = ""
        s2 = ""
        for i in range(len(strs)):
            n = len(strs[i])
            s1 += str(n) + ','
            s2 += strs[i]
        encoded_str = s1 + '#' + s2
    
        return encoded_str

    def decode(self, s: str) -> List[str]:
        print(s)
        res = []   
        len_arr = []
        i = 0
        while s[i] != '#':
            j = i
            while s[j] != ',':
                j += 1

            len_arr.append(int(s[i:j]))
            i = j + 1

        res = []
        for it in len_arr:
            if it == 0:
                res.append("")
                continue
            st = i + 1
            en = i + it + 1
            curr_str = s[st:en]
            res.append(curr_str)
            i += it

        return res