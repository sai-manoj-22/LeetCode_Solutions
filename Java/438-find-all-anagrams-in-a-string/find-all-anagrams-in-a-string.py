class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        a = len(p)
        b=sorted(p)
        l = []
        if b==sorted(s[:a]):
            l.append(0)
        for i in range(a,len(s)):
            if b==sorted(s[i-a+1:i+1]):
                l.append(i-a+1)
        return l