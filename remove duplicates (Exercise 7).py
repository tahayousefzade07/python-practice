numbers = [1, 2, 2, 4, 5, 5, 5, 7, 1]

new_numbers=[]

for n in numbers:
    if n not in new_numbers:
        new_numbers.append(n)
    else:
        pass

print(new_numbers)

print(set(numbers))