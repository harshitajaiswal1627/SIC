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
stack=Stack()
items=[10*i for i in range(1,10)]
for item in items:
    stack.push(item)
    if(item//10)%2==0:
        stack.pop()
print(stack)