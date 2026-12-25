class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # init max = -1
        # reverse iteration 
        # new max = max(oldmax, arr[i])
        rightMax = -1
        n = len(arr) - 1 # start is our last point

        for i in range(n, -1, -1): # reverse the traversal
            newMax = max(rightMax, arr[i]) # compare our -1 to the previous item in arr
            arr[i] = rightMax # compute our rightmax to be our current item in arr
            rightMax = newMax
        return arr
        