class Solution:
    def isPalindrome(self, s: str) -> bool:
        niska = "".join(char.lower() for char in s if char.isalnum())
        return niska == niska[::-1]