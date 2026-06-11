class Deque:
    def __init__(self):
        self.queue=[]
    def add_first(self,item):
        self.queue.insert(0,item)
    def remove_first(self):
        return None if len(self.queue)==0 else self.queue.pop(0)
    def add_last(self,item):
        self.queue.append(item)
    def remove_last(self):
        return None if len(self.queue)==0 else self.queue.pop()
queue=Deque()
print(queue.queue)
queue.add_first(10)
print(queue.queue)
queue.add_first(20)
print(queue.queue)
queue.add_last(30)
print(queue.queue)
queue.add_last(40)
print(queue.queue)
queue.remove_first()
print(queue.queue)
queue.remove_last()
print(queue.queue)