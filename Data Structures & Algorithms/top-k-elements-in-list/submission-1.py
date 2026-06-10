class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        recnik = {}
        for i, num in enumerate(nums):
            if num not in recnik:
                recnik[num] = 0
            recnik[num] += 1
        
        sorted_recnik = sorted(recnik.items(), key = lambda x: x[1],reverse = True)
        lista = []
        for  i,(broj,frekvencija) in enumerate(sorted_recnik):
            if i>=k:
                return lista
            lista.append(broj)
        
        return lista
