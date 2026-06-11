class Queue:
    def __init__(self):
        self.queue=[]
    def __str__(self):
        return str(self.queue)
    def is_empty(self):
        return True if len(self.queue)==0 else False
    def enqueue(self,item):
        self.queue.append(item)
    def dequeue(self):
        return None if self.is_empty() else self.queue.pop(0)
    def peek(self):
        return None if self.is_empty() else self.queue[0]
    def size(self):
        return len(self.queue)
queue=Queue()
items=[10*i for i in range(1,10)]
for item in items:
    queue.enqueue(item)
    if(item//10)%2==0:
        queue.dequeue()
print(queue)