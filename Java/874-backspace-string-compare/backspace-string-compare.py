class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def convert(str1):
            arr = []

            for ch in str1:
                if ch == '#':
                    if len(arr) > 0:
                        arr.pop()
                else:
                    arr.append(ch)

            return "".join(arr)

        return convert(s) == convert(t)
        