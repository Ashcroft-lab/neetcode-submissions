from _heapq import heapreplace
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ctr = Counter(nums)
        pq = [(-y, -x) for x, y in ctr.items()]
        heapq.heapify(pq)
        res = []
        for _ in range(k):
            _, num = heapq.heappop(pq)
            res.append(-num)
        return res