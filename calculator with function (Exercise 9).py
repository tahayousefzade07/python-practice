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
    else:
        break


first_number=int(first_number)
secound_number=int(secound_number)
operation=int(operation)

def plus(a,b):
    answer=a+b
    print(f'\nthe answer is {answer}')
if operation==1:
    plus(first_number,secound_number)

def minus(a,b):
    answer=a-b
    print(f'\nthe answer is {answer}')
if operation==2:
    minus(first_number,secound_number)

def times(a,b):
    answer=a*b
    print(f'\nthe answer is {answer}')
if operation==3:
    times(first_number,secound_number)

def devided_by(a,b):
    if b==0:
        print(f'\ndivision cannot be performed')
    else:
        answer=a/b
        print(f'\nthe answer is {answer}')
if operation==4:
    devided_by(first_number,secound_number)

def remainder(a,b):
    if b==0:
        print(f'\nremainder cannot be performed')
    else:
        answer=a%b
        print(f'\nthe answer is {answer}')
if operation==5:
    remainder(first_number,secound_number)

def power(a,b):
    answer=a**b
    print(f'\nthe answer is {answer}')
if operation==6:
    power(first_number,secound_number)