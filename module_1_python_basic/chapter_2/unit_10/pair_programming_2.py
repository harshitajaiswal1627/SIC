s_list=['abc','bcd','bcdefg','abba','cddc','opq']
longest=s_list[0]
for i in range(0,len(s_list)):
    if s_list[i]>longest:
        longest=s_list[i]
print(f'The longest string : {longest}')