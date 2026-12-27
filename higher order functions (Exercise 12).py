numbers = [1, 2, 3, 4, 5, 6]


result=map(lambda num:num*2,numbers)
print(list(result))

result=filter(lambda num:num%2==0,numbers)
print(list(result))

result = map(lambda num:num**2, numbers)
print(list(result))

result=[num*2 for num in numbers]
print(result)

result=[num for num in numbers if num%2==0]
print(result)

result=[num**2 for num in numbers]
print(result)