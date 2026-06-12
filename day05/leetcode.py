class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        L = 0
        current_sum = 0
        min_len = float('inf')  # infinity - no answer yet
        
        for R in range(len(nums)):
            
            # R add to sum
            current_sum += nums[R]
            
            # sum >= target aana shrink pannu
            while current_sum >= target:
                min_len = min(min_len, R - L + 1)
                current_sum -= nums[L]
                L += 1
        
        # answer illa na 0 return
        return min_len if min_len != float('inf') else 0