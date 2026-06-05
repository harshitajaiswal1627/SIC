tup=(1,2,5,4,3,2,1,4,7,8,9,9,7,3,9)
print(f'Given tuples: {tup}')
count_dic={}
for i in range(1,10):
    count=0
    for j in tup:
        if i==j:
            count+=1
    count_dic[i]=count
ans_key=1
ans_count=count_dic[ans_key]
for key in count_dic.keys():
    if count_dic[key]>ans_count:
        ans_key=key
        ans_count=count_dic[key]
print(f'The most frequent element: {ans_key}')