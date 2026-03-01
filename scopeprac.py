# Local vs Global Scope Instruction:
# num1 = 1 #Global

# def test():
#     num1 = 2 #Local
#     print(num1)

# print(num1)
# test()

# Namespace Exploration Instruction:
def counting():
    count = 1
    print(count)

def logging():
    count = 11
    print(count)
    
counting()
logging()