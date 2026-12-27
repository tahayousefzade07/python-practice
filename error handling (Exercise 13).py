# while True:
#     age=input(f'enter your age: ')
#     if not age.isdigit():
#         print(f'you must enter your age by number\n')
#     else:
#         break

# try:
#     age=input(f'enter your age: ')
#     if not age.isdigit():
#         raise Exception(f'you must enter your age by positive number')
# except Exception as error:
#     if int(age)<0:
#      print(error)

try:
    age = int(input('Enter your age: '))

    if age < 0:
        raise ValueError('Invalid age')
except ValueError as error:
    print(error)