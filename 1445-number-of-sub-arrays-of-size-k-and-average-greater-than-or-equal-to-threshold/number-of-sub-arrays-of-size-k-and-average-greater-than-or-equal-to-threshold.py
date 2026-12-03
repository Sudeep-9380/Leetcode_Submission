class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        left=0
        window_sum=0
        ans=0
        for right in range(len(arr)):
            window_sum+=arr[right]
            if right-left+1==k:
                if window_sum/k>=threshold:
                    ans+=1

                window_sum-=arr[left]
                left+=1
        return ans