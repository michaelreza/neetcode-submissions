class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        num_map = {}
        for i, n in enumerate(numbers):
            if (target - n) in num_map:
                return [num_map[target - n], i+1]
            num_map[n] = i + 1
        return []
        