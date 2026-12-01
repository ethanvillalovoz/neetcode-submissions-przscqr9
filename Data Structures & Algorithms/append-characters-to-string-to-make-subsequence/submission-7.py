class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        
        p = 0

        for i in range(len(s)):
            if p < len(t) and s[i] == t[p]:
                p += 1

        return len(t) - p