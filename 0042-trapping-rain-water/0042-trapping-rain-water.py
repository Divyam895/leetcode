class Solution:
    def trap(self, height: list[int]) -> int:
        right=height[:]
        left=height[:]
        sum=0
        for i in range(1,len(height)):
            left[i]=max(left[i-1],left[i])
        for i in range(len(height)-2,-1,-1):
            right[i]=max(right[i+1],right[i])
        for i in range(0,len(height)):
            sum+=min(right[i],left[i])-height[i]
        return sum