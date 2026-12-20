class Solution:
    def reverseWords(self, s: str) -> str:
        strs = s.split()
        return " ".join(strs[::-1])