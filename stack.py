import utils.session
stack =[]
stack.append("Physics")
stack.append("Math")
stack.append("CSE")



print(stack)

stack.pop()
print(stack)

stack.pop()
print(stack)

stack.pop()
print(stack)

if not stack:
    print("Empty Element")
