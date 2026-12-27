while True:
    first_number=input(f'enter your first number: ')
    if not first_number.isdigit():
        print(f'you must enter number\n')
    else:
        break

while True:
    secound_number=input(f'enter your secound number: ')
    if not secound_number.isdigit():
        print(f'you must enter number\n')
    else:
        break

while True:
    operation=input(f'\nenter the operation\n1.plus\n2.minus\n3.times\n4.devided by\n5.remainder\n6.power\n')
    if not operation.isdigit():
        print(f'you must enter number\n')
    elif int(operation) not in range(1,7):
        print(f'you must enter a number between 1 and 6\n')
        print(type(operation))
    else:
        break


first_number=int(first_number)
secound_number=int(secound_number)
operation=int(operation)

if operation==1:
    answer=first_number+secound_number
    print(f'\nthe answer is {answer}')
elif operation==2:
    answer=first_number-secound_number
    print(f'\nthe answer is {answer}')
elif operation==3:
    answer=first_number*secound_number
    print(f'\nthe answer is {answer}')
elif operation==4:
    if secound_number==0:
        print(f'\ndivision cannot be performed')
    else:
        answer=first_number/secound_number
        print(f'\nthe answer is {answer}')
elif operation==5:
    if secound_number==0:
        print(f'\nremainder cannot be performed')
    else:
        answer=first_number%secound_number
        print(f'\nthe answer is {answer}')
elif operation==6:
    answer=first_number**secound_number
    print(f'\nthe answer is {answer}')