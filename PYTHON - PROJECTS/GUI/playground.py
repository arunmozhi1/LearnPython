def add(*numbers):
    print (numbers)
    sum = 0
    for i in numbers:
        sum += i
    return sum

print(add(2,3,4,5))
print(add(*range(1,101)))

print(range(1,101))
print(*range(1,101)) 


def calculate(**kwargs):
    print(kwargs)


print(calculate(add=2, mul=2, div=2, sub=2))