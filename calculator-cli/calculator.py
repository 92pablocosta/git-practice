def add(a, b):
    """Adds two numbers"""
    return a + b

def subtraction(a, b):
    result = 0
    if a > b:
	    return a - b
    else:
	    return b - a

def division(a, b):
    if b == 0:
	    print('Cannot divide by 0.')
    else:
	    return a / b

def multiplication(a, b):
    return a * b


a = int(input('Type the first number: '))
b = int(input('Type the second number: '))

print(f'{a} + {b} = {add(a, b)}')
