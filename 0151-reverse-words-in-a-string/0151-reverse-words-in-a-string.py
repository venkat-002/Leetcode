class Solution:
    def reverseWords(self, s: str) -> str:
        text = s[::-1]
        res=" ".join(word[::-1] for word in text.split())
        return res
        