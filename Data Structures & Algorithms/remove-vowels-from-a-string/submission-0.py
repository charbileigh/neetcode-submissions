class Solution:
    def removeVowels(self, s: str) -> str:

        string = 'aeiouAEIOU'

        return "".join(c for c in s if c not in string)