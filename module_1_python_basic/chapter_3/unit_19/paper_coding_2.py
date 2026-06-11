n_list=[1,2,3,4,5,6,7,8,9,10]
print(f'list: {n_list}')
even_list=list(filter(lambda num:num%2==0,n_list))
print(f'even list: {even_list}')