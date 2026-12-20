
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        result = len(nums) != len(set(nums))
        return result