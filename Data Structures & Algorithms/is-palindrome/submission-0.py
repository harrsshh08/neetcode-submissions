class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_str = re.sub(r'[^a-zA-Z0-9]', '', s)
        s = cleaned_str.lower()
        # print(s)
        n = len(s)
        st = 0
        en = n - 1

        while (st < en):
            if s[st] != s[en]:
                return False
            st += 1
            en -= 1

        return True
            