table={
    'I':1,
    'V':5,
    'X':10,
    'L':50,
    'C':100,
    'D':500,
    'M':1000
}
def roman_to_int(s):
    result=0
    for i in range(len(s)-1):
        if(table[s[i]]<table[s[i+1]]):
            print(table[s[i]])
            print(table[s[i+1]])
            result-=table[s[i]]
        else:
            result+=table[s[i]]
    return result+table[s[-1]]
roman=input("Enter a roman number: ")
number=roman_to_int(roman)
print(number)