class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
            hashMap={}
            for i in range(len(nums)):
                if (target-nums[i]) in hashMap:
                    j = hashMap[target-nums[i]]
                    if (i>j):
                        return [j, i]
                    else:
                        return [i, j]
                
                hashMap[nums[i]] = i
