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
stack = Stack()
stack.push("Banana")
stack. push("Apple")
stack. push("Tomato")
stack.pop()
stack.push("Strawberry")
stack.push("Grapes")
stack.pop()
print(stack)