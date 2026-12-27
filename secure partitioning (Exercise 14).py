
try:
    first_num = int(input('Enter your first number: '))
    second_num = int(input('Enter your second number: '))

    if second_num == 0:
        raise ValueError('Your second number cannot be zero.')

    result = first_num / second_num
    print(f'Result: {result}')

except ValueError as error:
    print(f'Error: {error}')