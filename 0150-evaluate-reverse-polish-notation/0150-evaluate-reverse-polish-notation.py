class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        store = {'+','*','/','-'}
        for token in tokens:
            if token not in store:
                stack.append(int(token))
            else:
                right = int(stack.pop())
                left = int(stack.pop())
                if token == '+':
                    stack.append(left + right)
                elif token == '*':
                    stack.append(left * right)
                elif token == '-':
                    stack.append(left - right)
                elif token == '/':
                    stack.append(int(left / right))
                
        return stack[-1]