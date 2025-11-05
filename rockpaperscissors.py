#imported the random method 
import random
#making the choices to the user 
choices=['rock','paper','scissors']
#opponent machine random selections happen here 
machine_choice = random.choice(choices)
#displaying information to the user 
print("WELOCME TO THE GAME ")
print('type rock , paper or scissors')
print('type exit to quit the game ')
#checking the conditions 
while True:
    user_choice=str(input("enter your choice :"))
    if user_choice==exit:
        print("see you soon!")
        if user_choice not in choices:
            print('enter the valid details !')
            continue
    print(f"machine_choice :{machine_choice}")
    if user_choice==machine_choice:
        print("it's a tie ")
    elif user_choice=='rock' and machine_choice=='scissors' or\
        user_choice=='paper' and machine_choice=='rock' or \
        user_choice=='scissors'and machine_choice=='paper':
            print('you win @!')
    else:
        print('you loose !')
        
    