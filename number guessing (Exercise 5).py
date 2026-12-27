import random

computer_num=random.randint(1,5)

while True:
    while True:
        your_num=input(f'enter your guess number: ')
        if not your_num.isdigit():
            print(f'you must enter your guess number\n')
        else:
            break
        
    your_num=int(your_num)

    if computer_num<your_num:
        print(f'too hight')
    elif computer_num>your_num:
        print(f'too low')
    elif computer_num==your_num:
        print(f'correct')
        break