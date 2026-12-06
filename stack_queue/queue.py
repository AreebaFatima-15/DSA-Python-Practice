
queue = []
def enqueue(value):
    queue.append(value)
def dequeue():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        return queue.pop(0)
enqueue(10)
enqueue(20)
enqueue(30)
print("Queue:", queue)
print("Removed:", dequeue())
print("Updated Queue:", queue)
