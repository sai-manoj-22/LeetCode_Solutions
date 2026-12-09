class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
    
        freq = [0] * 128

        i = 0
        max_len = 0

        for j in range(len(s)):

            freq[ord(s[j])] += 1

            while freq[ord(s[j])] > 1:
                freq[ord(s[i])] -= 1
                i += 1

            max_len = max(max_len, j - i + 1)

        return max_len