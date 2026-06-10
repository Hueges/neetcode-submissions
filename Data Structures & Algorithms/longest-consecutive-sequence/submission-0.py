class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        najduzi_niz = 0

        for num in num_set: 
            if (num - 1) not in num_set:
                trenutni_broj = num
                trenutna_duzina = 1

                while (trenutni_broj + 1) in num_set:
                    trenutni_broj += 1
                    trenutna_duzina += 1
                
                najduzi_niz = max(najduzi_niz, trenutna_duzina)
            
        return najduzi_niz
            
            
            