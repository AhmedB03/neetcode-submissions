class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i,x in enumerate(temperatures):
            if stack:
                while stack and x > temperatures[stack[-1]]:
                    temp = stack.pop()
                    res[temp] = (i - temp)
            stack.append(i)
        
        
        
        return res

