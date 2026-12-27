from pathlib import Path
import json

p=Path(r'H:\Programming\Learning\Python\Final Exercise\Lesson 1 to 13\Mixed-use project\Students.json')
student=[{"name": "Ali","age": 18,"scores": [18, 16, 20]}]
add_data=json.dumps(student)
p.write_text(add_data)

while True:
    while True:
        operation = input(
            '\n===== Student Management =====\n\n'
            '1. Add student\n'
            '2. Show students\n'
            '3. Search student\n'
            '4. Delete student\n'
            '5. Calculate average\n'
            '6. Save to file\n'
            '7. Load from file\n'
            '8. Exit\n'
        )

        if not operation.isdigit():
            print('You must enter a number.\n')
        elif int(operation) not in range(1, 9):
            print('You must enter a number between 1 and 8.\n')
        else:
            break

    if int(operation)==1 :
        new_student_name=input('\nEnter your student name: ')
        new_student_age=int(input('Enter your student age: '))
        scores_input = input('Enter student scores separated by commas: ')
        new_student_scores = list(map(float, scores_input.split(',')))
        new_student={"name": new_student_name,"age": new_student_age,"scores":new_student_scores}

        student.append(new_student)
        data = json.dumps(student, indent=4)
        p.write_text(data, encoding='utf-8')

        print('\nStudent added successfully!')

    if int(operation)==2:
        for n in student:
            data = json.dumps(student, indent=4)
            read_data=json.loads(data)
            print(f'\n{n}')

    if int(operation) == 3:
        search_name = input('\nEnter student name: ')
        found = False
        for n in student:
            if search_name.lower() == n['name'].lower():
                print(n)
                found = True
                break
        if not found:
            print('Student not found')

    if int(operation)==4:
        delete_name=input('\nEnter student name: ')
        found=False
        for n in student:
            if delete_name.lower()==n['name'].lower():
                student.remove(n)
                found=True
                print('Student deleted successfully!')
                break
        if not found:
            print('Student not found')

    if int(operation)==5:
        student_name=input('\nEnter student name: ')
        found=False
        for n in student:
            if student_name.lower()==n['name'].lower():
                scores=n['scores']
                average=sum(scores)/len(scores)
                print(f"Average score: {average:.2f}")
                found=True
                break
        if not found:
            print('Student not found.')

    if int(operation) == 6:
        data = json.dumps(student, indent=4)
        p.write_text(data, encoding='utf-8')
        print('Students saved successfully!')

    if int(operation) == 7:
        data = p.read_text(encoding='utf-8')
        student = json.loads(data)
        print('Students loaded successfully!')

    if int(operation)==8:
        break