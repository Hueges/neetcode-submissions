class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapa = {}
        for i, num in enumerate(nums):
            difference = target - num
            if difference in mapa:
                return [mapa[difference], i]
            mapa[num] = i
