class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_total = sum(nums[:k])
        best_avg = window_total / k
        for i in range(0,len(nums)-k):
            # print(f'window_total {window_total}')
            # print(f'NUMS - {nums[i]}')
            # print(f'NUMS - {nums[i+k]}')
            window_total-=nums[i]
            window_total+=nums[i+k]
            avg = window_total / k
            best_avg = max(best_avg,avg)
        return best_avg
        