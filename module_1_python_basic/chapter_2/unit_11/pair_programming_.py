fruits_dic={'apple':6000,'banana':5000,'orange':4000}
fruits_key_list=[]
for key in fruits_dic.keys():
    fruits_key_list.append(key)
print(fruits_key_list)
if 'apple' in fruits_key_list:
    print('apple is in fruits_dic.')
else:
    print('apple is not in fruits_dic')
if 'mango' in fruits_key_list:
    print('mango is in fruits_dic.')
else:
    print('mango is not in fruits_dic')