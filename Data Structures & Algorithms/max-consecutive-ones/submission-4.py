class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cnt, max_cnt = 0, 0 # setting up my two pointers to traverse through the array

        for i in nums:
            if i == 1: # When we land to a 1, increase our count by 1
                cnt += 1
            else: # When we land on a zero, reset back to 0
                cnt = 0
            max_cnt = max(cnt, max_cnt) # Find the max between out count, and max_count (previous value) and store it
        return max_cnt 