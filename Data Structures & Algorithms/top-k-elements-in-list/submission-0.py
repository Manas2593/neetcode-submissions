class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        N = len(nums)
        l = [[] for _ in range(N+1)]
        ans=[]

        m = {}

        for n in nums:
            m[n] = m.get(n, 0)+1

        for key, value in m.items():
            l[value].append(key)

        for i in range(len(l)-1, -1, -1):
            for num in l[i]:
                ans.append(num)

                if len(ans) == k:
                    return ans
            

        