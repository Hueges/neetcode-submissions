class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map1 = {}
        for i, num in enumerate(nums):
            difference = target - num
            if difference in map1:
                return [map1[difference], i]
            
            map1[num] = i
                