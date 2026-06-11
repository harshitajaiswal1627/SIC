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
        return None if self.is_empty else self.queue[0]
    def size(self):
        return len(self.queue)
def josephus(n,k):
    sequence=[]
    queue=Queue()
    for i in range(1,n+1):
        queue.enqueue(i)
    j=1
    while(queue.size()>1):
        item=queue.dequeue()
        if j%k==0:
            sequence.append(item)
        else:
            queue.enqueue(item)
        j+=1
    sequence.append(queue.dequeue())
    return sequence
n=int(input("Input the number of people: "))
k=int(input("Input the number to be skipped: "))
print(josephus(n,k))