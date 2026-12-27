from pathlib import Path

P=Path(r'H:\Programming\Learning\Python\Final Exercise\Lesson 1 to 13\Data storage  (Exercise 19)\people.txt')

with open(P,'w') as data_center:
    data_center.write(input('Enter name: '))
    data_center.write(f',{input('Enter age: ')}')

while True:
    operation=input(f'\nEnter the operation\n1.Add person\n2.Show persons\n')
    if not operation.isdigit():
        print(f'You must enter number\n')
        continue
    elif int(operation) not in range(1,3):
        print(f'You must enter a number between 1 and 2\n')
        continue

    operation=int(operation)

    if operation==1:
        with open(P,'a') as data_center:
                data_center.write(f'\n{input('Enter name: ')}')
                data_center.write(f',{input('Enter age: ')}')
                
    if operation==2:
        with open(P,'r') as data_center:
            data=data_center.read()
            print(f'\n{data}')