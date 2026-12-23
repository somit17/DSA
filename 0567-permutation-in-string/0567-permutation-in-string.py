class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if not s1 or len(s1) > len(s2):
            return False

        s1_counter = Counter(s1)
        k = len(s1)
        s2_counter = Counter(s2[:k])
        if s1_counter == s2_counter:
            return True
        for end in range(len(s2)-k):
            trailing_char = s2[end]
            leading_char = s2[end + k]
            s2_counter[trailing_char]-=1
            if s2_counter[trailing_char] == 0:
                del s2_counter[trailing_char]
            s2_counter[leading_char]+=1
            if s1_counter == s2_counter:
                return True
        return False
