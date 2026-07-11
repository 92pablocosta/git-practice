def adda(a, b):
    return a + b

def subtraction(a, b):
    result = 0
    if a > b:
	return a - b
    else:
	return b - a


a = int(input('Type the first number: ')
b = int(input('Type the second number: ')

print(f'{a} + {b} = {soma(a, b)}')

