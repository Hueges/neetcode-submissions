class Solution:

    def encode(self, strs: List[str]) -> str:
        rezultat = []
        for s in strs:
            rezultat.append(f"{len(s)}#{s}")
        return "".join(rezultat)
    def decode(self, s: str) -> List[str]:
        lista =[]
        i = 0
        while i < len(s):
            j = i
            while s[j]!= '#':
                j += 1
            
            duzina = int(s[i:j])
            i = j + 1

            rec = s[i:i + duzina]
            lista.append(rec)

            i += duzina
        return lista
