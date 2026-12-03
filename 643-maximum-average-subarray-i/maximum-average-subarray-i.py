class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left=0
        window_sum=0
        ans=float('-inf')
        for right in range(len(nums)):
            window_sum+=nums[right]

            if right-left+1==k:
                ans=max(ans,window_sum/k)

                window_sum-=nums[left]
                left+=1
        return ans
        