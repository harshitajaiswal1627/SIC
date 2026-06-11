class HashTable:
    def __init__(self,size):
        self.size=size
        self.table={}
        for i in range(size):
            self.table[i]=[]
    def hash(self,key):
        return key%self.size
    def get(self,key):
        return self.table[self.hash(key)]
    def put(self,key,value):
        bucket=self.get(key)
        if value not in bucket:
            bucket.append(value)
ht=HashTable(10)
books=[
    "The Little Prince",
    "The Old Man and the Sea",
    "The Little Mermaid",
    "Beauty and the Beast",
    "The Last Leaf",
    "Alice in Wonderland"
]
for book in books:
    key=sum(map(ord,book))
    ht.put(key,book)
    for key in ht.table.keys():
        print(key,ht.table[key])