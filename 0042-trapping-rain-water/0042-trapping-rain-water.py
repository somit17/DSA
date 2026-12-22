class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        left_max = self.get_left_max_array(height,n)
        right_max = self.get_right_max_array(height,n)
        sum = 0
        for i in range(0,n):
            h = min(left_max[i],right_max[i]) - height[i]
            sum+=h
        
        return sum
    
    def get_left_max_array(self,height,n):
        left_max = [0] * n
        for i in range(0,n):
           left_max[i] = max(left_max[i-1],height[i]) 
        return left_max

    def get_right_max_array(self,height,n):
        right = [0] * n
        right[n - 1] = height[n - 1]
        for i in range(n-2,-1,-1):
           right[i] = max(right[i+1],height[i]) 
        return right