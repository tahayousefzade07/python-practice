while True:
    number=input(f'enter your number: ')
    if not number.isdigit():
        print(f'you must enter number\n')
    else:
        break

num=int(number)
result=0
while num > 0:
    if num%2==0:
        result += num
    num -= 1
print(result)