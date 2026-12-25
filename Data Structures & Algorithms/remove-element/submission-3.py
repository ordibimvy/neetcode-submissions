class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k, n = 0, len(nums)

        for i in range(n):
            if nums[i] != val: # skip through items that will be equal to val (illegal)
                nums[k] = nums[i] # copy legal values
                k = k + 1 # increment 
        print(k)
        return k 
