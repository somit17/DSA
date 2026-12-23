class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        start = 0
        window_sum = 0
        min_result = float('inf')

        for end in range(len(nums)):
            window_sum+=nums[end]
            #print(f'W - {window_sum}')
            while window_sum >= target:
                min_result = min(min_result,end-start+1)
                window_sum-=nums[start]
                start+=1
                 
        return 0 if min_result == float('inf') else min_result