class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        top = -1

        for token in tokens:
            if token == "+":
                top -= 1
                tokens[top] += tokens[top + 1]
            elif token == "-":
                top -= 1
                tokens[top] -= tokens[top + 1]
            elif token == "*":
                top -= 1
                tokens[top] *= tokens[top + 1]
            elif token == "/":
                top -= 1
                tokens[top] = int(tokens[top] / tokens[top + 1])
            else:
                top += 1
                tokens[top] = int(token)

        return tokens[0]
        
        
                
        