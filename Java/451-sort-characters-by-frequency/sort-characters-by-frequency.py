class Solution:
    def frequencySort(self, s: str) -> str:
        
        freq = [0] * 128

        for ch in s:
            freq[ord(ch)] += 1

        result = ""

        for i in range(len(s)):
            max_freq = 0
            max_char = 0

            for j in range(128):
                if freq[j] > max_freq:
                    max_freq = freq[j]
                    max_char = j

            result += chr(max_char) * max_freq
            freq[max_char] = 0

        return result