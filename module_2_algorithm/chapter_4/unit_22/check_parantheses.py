class Stack:
    def __init__(self):
        self.stack=[]
    def __str__(self):
        return str(self.stack)
    def is_empty(self):
        return True if len(self.stack)==0 else False
    def push(self,item):
        self.stack.append(item)
    def pop(self):
        return None if self.is_empty() else self.stack.pop()
    def peek(self):
        return None if self.is_empty() else self.stack[-1]
def check_parantheses(expr):
    opening="[{("
    closing="]})"
    stack=Stack()
    for char in expr:
        if char in opening:
            stack.push(char)
        elif char in closing:
            if stack.is_empty():
                return False
            if opening.index(stack.pop())!=closing.index(char):
                return False
    return stack.is_empty()
str=input("Input a string of parantheses: ")
print("Valid" if check_parantheses(str) else "Invalid")