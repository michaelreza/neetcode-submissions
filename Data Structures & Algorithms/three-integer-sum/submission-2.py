class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = {}
        nums.sort()
        i = 0
        while i < len(nums):
            target = -nums[i]

            num_map = {}
            for num in nums[i+1:]:
                if num in num_map:
                    res[f"{nums[i]}{num_map[num]}{num}"] = [nums[i], num_map[num], num]
                num_map[target-num] = num
            i+=1

        return list(res.values())

        