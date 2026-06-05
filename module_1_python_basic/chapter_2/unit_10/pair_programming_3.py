s_list=['abc','bcd','bcdefg','abba','cddc','opq']
s_list.sort(key=len)
shortest_length=len(s_list[0])
i=0
ans_list=[]
while len(s_list[i])==shortest_length:
    ans_list.append(s_list[i])
    i+=1
print(f'The shortest strings: ',ans_list)