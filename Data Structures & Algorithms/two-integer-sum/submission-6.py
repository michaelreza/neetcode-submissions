class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        partial_targets = {}
        for i, n in enumerate(nums):
            partial_target = target - n
            if partial_target in partial_targets:
                return [partial_targets[partial_target], i]
            partial_targets[n] = i
        
        return []