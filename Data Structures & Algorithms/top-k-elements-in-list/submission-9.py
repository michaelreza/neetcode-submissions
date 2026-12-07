from bisect import bisect_left
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        for n in nums:
            if n not in counts:
                counts[n] = 0
            counts[n] += 1

        counts = [(v,k) for k,v in counts.items()]
        counts.sort()

        return [c[1] for c in counts[-k:]]
        # return [int(list(c)[1]) for c in counts[len(counts) - k:]]