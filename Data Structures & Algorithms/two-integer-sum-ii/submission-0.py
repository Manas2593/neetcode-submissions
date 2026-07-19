class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
            n=len(numbers)
            left=0
            right=n-1

            while(right>left):
                curr=numbers[left]+numbers[right]

                if curr == target:
                    return [left+1, right+1]
                elif curr>target:
                    right-=1
                else:
                    left+=1