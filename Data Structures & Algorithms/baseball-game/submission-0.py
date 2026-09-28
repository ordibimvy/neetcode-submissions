class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = [] # create an empty stack this is where we will be storing out values 

        # now we will iterate through our list and when we find letters and numbers we will 
        # run a conitional to test out what we will do with them

        for op in operations: # for every item in operations, go through it
            if op == '+':
                stack.append(stack[-1] + stack[-2]) # take the last 2 values in stack, sum them up then add them as one item to the stack 
            elif op == 'D':
                stack.append(2 * stack[-1]) # if we get d, double the most recent item in the top of our stack
            elif op == 'C':
                stack.pop() # when we find c, test the most recent value in the stack and eliminate it because weve met the value of C 
            else:
                stack.append(int(op)) # if it is just a number then turn it into a integer and add it to the top of the stack . 
        return (sum(stack)) # now add every value in the stack together 


    
