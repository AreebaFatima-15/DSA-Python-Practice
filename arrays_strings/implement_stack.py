
stack = []
def push(value):
    stack.append(value)
def pop():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        return stack.pop()
def peek():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        return stack[-1]
push(10)
push(20)
push(30)

print("Stack:", stack)
print("Top Element:", peek())
print("Removed Element:", pop())
print("Updated Stack:", stack)
