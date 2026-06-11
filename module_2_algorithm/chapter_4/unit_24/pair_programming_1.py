def word_count(S,x):
    count=0
    for i in S:
        if x==i:
            count+=1
    return count 
S=list(input("Enter a sentence: ").split(" "))
x=input("Enter a word to search: ")
count=word_count(S,x)
print(f"In S, '{x}' has appeared {count} times")