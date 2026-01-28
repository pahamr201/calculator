


print('hello welcome to the calculator')

def add(x, y):
    return x + y 

def substract(x, y):
    return x - y 

def multi(x, y):
    return x * y 

def divi(x, y):
    return x / y

while True:  

    while True:
        try:
            x = int(input('please input the first number: '))
            break
        except ValueError:
            print("please input a valid number")

    while True:
        try:
            y = int(input('please input the second number: '))
            break
        except ValueError:
            print("please input a valid number")

    while True:
        thing = input(
            'please say what you wish to do (add, substract, multiply, divide): '
        ).lower()

        if thing == 'add':
            print(f'your total is {x + y}')
            break
        elif thing == 'substract':
            print(f'your total is {x - y}')
            break
        elif thing == 'multiply':
            print(f'your total is {x * y}')
            break
        elif thing == 'divide':
            if y == 0:
                print("you can't divide by zero")
            else:
                print(f'your total is {x / y}')
                break
        else:
            print('please enter a valid operation!')

   
    while True:
        again = input(
            'do you want to do another calculation? (yes/no): '
        ).lower()

        if again == 'yes':
            break  
        elif again == 'no':
            print('thank you for using the calculator')
            exit()
        else:
            print('please answer with yes or no')
