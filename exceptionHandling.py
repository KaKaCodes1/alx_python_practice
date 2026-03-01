# try:
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))
#     division = num1 / num2
# except ZeroDivisionError as e:
#     print(e)
# else:
#     print(f"When you divide {num1} and {num2} you get {division}")

# try:
#     f = open('alx_python_practice/trying.txt')
# except FileNotFoundError as e:
#     print(e)
# else:
#     print(f.read())
#     f.close()

class ValueTooHighError(Exception):
    def __init__(self, num):
        self.num = num
    def __str__(self):
       return f"Number you entered {self.num} is more than 100"
while True:
    try:
        num = int(input("Enter your number: "))
        if num > 100:
            raise ValueTooHighError(num)
    except ValueTooHighError as e:
        print(e)
    except ValueError as e:
        print(e)
    else:
        print(f"Number picked, {num} is A-Okay")
        break
