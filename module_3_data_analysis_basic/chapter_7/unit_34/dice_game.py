import random
import time
def roll_dice(n):
    dice=[]
    for i in range(n):
        dice.append(random.randint(1,6))
    return dice

def roll_again(choices,dice_list):
    print("Rolling again...")
    time.sleep(3)
    for i in range(len(choices)):
        if choices[i]=='r':
            dice_list[i]=random.randint(1,6)
    time.sleep(3)

def computer_strategy1(n):
    print("Computer is thinking...")
    time.sleep(3)
    choices=''

def computer_strategy2(n):
    print("Computer is thinking...")
    time.sleep(3)
    choices=''
    for i in range(n):
        if computer_rolls[i]<5:
            choices=choices+'r'
        else:
            choices=choices+'-'
    return choices

def find_winner(cdice_list,udice_list):
    computer_total=sum(cdice_list)
    user_total=sum(udice_list)
    print("Computer total",computer_total)
    print("User total",user_total)
    if user_total>computer_total:
        print("User wins")
    elif user_total<computer_total:
        print("Computer wins")
    else:
        print("It is a tie")

number_dice=input("Enter number of dice: ")
number_dice=int(number_dice)
ready=input("Ready to start? Hit any key to continue")
user_rolls=roll_dice(number_dice)
print("User first roll: ",user_rolls)
user_choices=input("Enter - to hold or r to roll again: ")
while len(user_choices)!=number_dice:
    print("You must enter",number_dice,"choices")
    user_choices=input("Enter - to hold or r to roll again: ")
roll_again(user_choices,user_rolls)
print("Player new Roll: ",user_rolls)
print("Computer's turn")
computer_rolls=roll_dice(number_dice)
print("Computer first roll: ",computer_rolls)
computer_choices=computer_strategy2(number_dice)
print("Computer new Roll: ",computer_rolls)
roll_again(computer_choices,computer_rolls)
print("Computer new Roll: ",computer_rolls)
find_winner(computer_rolls,user_rolls)