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
print(queue)
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print(queue)
print(queue.size())
queue.enqueue(50)
queue.enqueue(60)
print(queue)
print(queue.size())
print(queue.dequeue())
print(queue.dequeue())
print(queue)
print(queue.size())