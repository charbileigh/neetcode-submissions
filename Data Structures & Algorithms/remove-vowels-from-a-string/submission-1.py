class Solution:
    def removeVowels(self, s: str) -> str:

        string = "AEIOUaeiou"

        return "".join(c for c in s if c not in string)