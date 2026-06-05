s_list=['abc','bcd','bcdefg','abba','cddc','opq']
l,ans=len(s_list[0]),0
for i in range(0,len(s_list)):
    if len(s_list[i])<l:
        l=len(s_list[i])
        ans=i
print(f'The shortest string : {s_list[ans]}')