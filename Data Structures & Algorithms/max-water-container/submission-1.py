class Solution:
    def maxArea(self, heights: List[int]) -> int:
            n=len(heights)
            left=0
            right=n-1

            maxArea=0

            while (right>left):
                area=(right-left)*min(heights[left], heights[right])
                maxArea=max(maxArea, area)

                if (heights[left]>heights[right]):
                    right-=1
                else:
                    left+=1

            return maxArea