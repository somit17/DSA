class Solution:
    def secondHighest(self, s: str) -> int:
        map = set()
        for ch in s:
            if ch.isnumeric():
                map.add(int(ch))
        print(map)
        if len(map) <= 1:
            return -1
        first,second = float('-inf'),float('-inf')
        for num in map:
            if num > first:
                second = first
                first = num
            elif num > second and num != first:
                second = num

        return second
        