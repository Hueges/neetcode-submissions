class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        count1 = {}

        for char in s:
            count1[char] = count1.get(char,0) + 1
        for char in t:
            count1[char] = count1.get(char,0) - 1
        
        for val in count1.values():
            if val!=0:
                return False

        return True