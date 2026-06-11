def find_heavy_coin(coins):
    group_A=sum(coins[0:3])
    group_B=sum(coins[3:6])
    if group_A>group_B:
        if coins[0]>coins[1]:
            return 0
        elif coins[0]<coins[1]:
            return 1
        else:
            return 2
    elif group_A<group_B:
        if coins[3]>coins[4]:
            return 3
        elif coins[3]<coins[4]:
            return 4
        else:
            return 5
    else:
        if coins[6]>coins[7]:
            return 6
        else:
            return 7
coins=[1,1,1,1,1,2,1,1]
ans=find_heavy_coin(coins)
print(f"The heaviest coin is {ans}")