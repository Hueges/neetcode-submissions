class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        recnik = {}
        for niska in strs:
            count = [0] * 26
            for char in niska:
                count[ord(char) - ord('a')] += 1
            
            kljuc = tuple(count)
            if kljuc not in recnik:
                recnik[kljuc] = []
            recnik[kljuc].append(niska)
        
        return list(recnik.values())
