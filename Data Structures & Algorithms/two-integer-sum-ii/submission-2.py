class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        vidjeni_brojevi = {}

        for trenutni_indeks, broj in enumerate(numbers):
            razlika = target - broj

            if razlika in vidjeni_brojevi:
                return [vidjeni_brojevi[razlika] + 1, trenutni_indeks + 1]

            vidjeni_brojevi[broj] = trenutni_indeks