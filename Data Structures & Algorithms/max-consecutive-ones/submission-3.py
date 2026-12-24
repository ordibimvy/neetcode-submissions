class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cnt, max_cnt = 0, 0 # setting up my two pointers to traverse through the array

        for i in nums:
            if i == 1:
                cnt += 1
            else:
                cnt = 0
            max_cnt = max(cnt, max_cnt)
        return max_cnt 