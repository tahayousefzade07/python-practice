
scores = [15, 18, 12, 20, 17, 9, 14]

print(sum(scores)/len(scores))

print(max(scores))
print(min(scores))

pass_num=0
for n in scores:
    if n>=15:
        pass_num+=1
    else:
        pass
print(pass_num)

print(sorted(scores))
print(scores)