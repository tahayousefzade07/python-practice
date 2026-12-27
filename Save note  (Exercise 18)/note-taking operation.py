from pathlib import Path

P=Path(r'H:\Programming\Learning\Python\Final Exercise\Lesson 1 to 13\Save note  (Exercise 18)\note.txt')

with open(P,'w') as file:
    file.write(input('Enter your note: '))


while True:
    operation=input(f'\nEnter the operation\n1.Add notes\n2.Show notes\n3.Exit\n')
    if not operation.isdigit():
        print(f'You must enter number\n')
        continue
    elif int(operation) not in range(1,4):
        print(f'You must enter a number between 1 and 3\n')
        continue

    operation=int(operation)

    if operation==1:
        with open(P,'w') as file:
            file.write(f'\n{input('\nEnter your note: ')}')

    
    if operation==2:
        with open(P,'r') as file:
            data=file.read()
            print(f'\nNote: \n{data}\n')

    if operation==3:
        break