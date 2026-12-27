while True:
    number = input('enter your number: ')
    try:
        number = int(number)
        break
    except ValueError:
        print('you must enter a number\n')


while True:
    operation=input(f'\nenter the operation\n1.is even?\n2.is positive?\n3.is prime?\n')
    if not operation.isdigit():
        print(f'you must enter number\n')
    elif int(operation) not in range(1,4):
        print(f'you must enter a number between 1 and 3\n')
    else:
        break

number=int(number)
operation=int(operation)

def is_even(num):
    if num%2==0 :
        return True
    else:
        return False
if operation==1:
    print(is_even(number))

def is_positive(num):
    if num>0 :
        return True
    else:
        return False
if operation==2:
    print(is_positive(number))

def is_prime(num):

    if num < 2:
        return False

    for x in range(2, num):
        if num % x == 0:
            return False

    return True