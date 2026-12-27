import sys

while True:
    your_name=input(f'input your name:')
    if not your_name.isalpha():
        print(f'invalid name')
    else:
        break
    
while True:
    your_age=input(f'input your age:')
    if not your_age.isdigit():
        print(f'invalid age')
    else:
        break

while True:
    your_height=input(f'input your height:')
    if not your_height.isdigit():
        print(f'invalid height')
    else:
        break

while True:
    your_weight=input(f'input your weight:')
    if not your_weight.isdigit():
        print(f'invalid weight')
    else:
        break
    

print(f'Name: {your_name}\nAge: {your_age}\nHeight: {your_height}\nWeight: {your_weight}')