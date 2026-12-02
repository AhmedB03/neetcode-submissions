import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        push = stack.append
        pop = stack.pop
        
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": lambda a, b: int(a / b),
        }
        
        for token in tokens:
            if token in ops:
                b, a = pop(), pop()
                push(ops[token](a, b))
            else:
                push(int(token))
                
        return stack[0]
        
        
                
        