class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0
        seen = set(nums)
        count = float('-inf')
        for num in seen:
            tempCount = -1
            if (num - 1) not in seen:
                tempCount = 0
                while num in seen:
                    tempCount+=1
                    num+=1
            count = max(count,tempCount)
        #print(f'COUNT {count}')
        return count

