class Solution:
    def isPalindrome(self, s: str) -> bool:
        niska = "".join(char.lower() for char in s if char.isalnum())
        n = len(niska)
        for i in range(n // 2):
            if niska[i] != niska[n-i-1]:
                return False
        return True