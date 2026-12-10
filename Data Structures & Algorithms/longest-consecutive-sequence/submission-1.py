class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_map = {}
        visited = set()
        for i, num in enumerate(nums):
            num_map[num] = i
        
        longest_consecutive = 0
        for num in nums:
            if num in visited:
                continue
            visited.add(num)
            left = num - 1
            right = num + 1
            consecutives = 1
            while left in num_map:
                visited.add(left)
                consecutives+=1
                left -= 1
            while right in num_map:
                visited.add(right)
                consecutives+=1
                right += 1
            longest_consecutive = max(longest_consecutive, consecutives)
        return longest_consecutive

            






        