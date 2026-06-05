sales_rec=(100,90,80,130,140,120,122,123,190,125)
ans=0
print(f'Daily sales record: {sales_rec}')
for i in range(0,len(sales_rec)-1):
    if sales_rec[i+1]<sales_rec[i]:
        ans+=1
print(f'In the past {len(sales_rec)} days, {ans} days had reduced sales compared to previous day.')