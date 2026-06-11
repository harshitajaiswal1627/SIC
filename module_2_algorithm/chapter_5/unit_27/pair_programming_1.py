def sort_char(word):
    word_list=list(word)
    n=len(word_list)
    for i in range(n):
        for j in range(n-1):
            if word_list[j]>word_list[j+1]:
                word_list[j],word_list[j+1]=word_list[j+1],word_list[j]
    return "".join(word_list)
word1=input("Enter word 1: ")
word2=input("Enter word 2: ")
new_word1=sort_char(word1)
new_word2=sort_char(word2)
if new_word1==new_word2:
    print(f"{word1} and {word2} are anagrams")
else: 
    print(f"{word1} {word2} and are not anagrams")
print(new_word1,new_word2)