class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for i in nums:
            counts[i] = counts.get(i, 0) + 1
        return sorted(list(counts.keys()), key=lambda x: counts[x], reverse=True)[:k]
