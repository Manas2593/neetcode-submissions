class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m={} # frequency map
        for n in nums:
            m[n]=m.get(n, 0)+1

        heap=[]
        for num, freq in m.items():
            heapq.heappush(heap, (freq, num))

            if len(heap)>k:
                heapq.heappop(heap)

        return [num for freq, num in heap]