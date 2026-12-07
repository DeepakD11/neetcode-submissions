class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for val in tokens:
            if val.lstrip('-').isdigit():
                stack.append(val)
            else:
                a = stack.pop()
                b = stack.pop()
                if val == '+':
                    stack.append(int(b)+int(a))
                elif val == '-':
                    stack.append(int(b)-int(a))
                elif val == '*':
                    stack.append(int(b)*int(a))
                else:
                    stack.append(int(b)/int(a))


        return int(stack[-1])