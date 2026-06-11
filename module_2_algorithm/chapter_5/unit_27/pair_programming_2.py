def sort_char(word):
    return "".join(sorted(word))
word1=input("Enter word 1: ")
word2=input("Enter word 2: ")
new_word1=sort_char(word1)
new_word2=sort_char(word2)
if new_word1==new_word2:
    print(f"{word1} and {word2} are anagrams")
else: 
    print(f"{word1} {word2} and are not anagrams")
print(new_word1,new_word2)