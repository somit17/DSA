from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num,freq in count.items():
            buckets[freq].append(num)
        #print(buckets)

        result = []
        for freq in range(len(buckets)-1,0,-1):
            #print(f'EACH STAGE -> FREQ -> {freq} -> bucket -> {buckets[freq]}')
            if len(result) == k:
                break
            result.extend(buckets[freq])
        return result