# # class Queue:

# #     def __init__(self):
# #         self.queue = []

# #     def enqueue(self , element ):
# #         self.queue.append(element)

# #     def dequeue(self ):
# #         # check whethere queue is empty 
# #         if self.isEmpty():
# #             return "Queue is Empty"
# #         return self.queue.pop(0)

# #     def peek(self):
# #         if self.isEmpty():
# #             return "Queue is Empty"
# #         return self.queue[0]

# #     def isEmpty(self):
# #         return len(self.queue) == 0

# #     def size(self):
# #         return len(self.queue)


# # myQueue = Queue()
# # # myQueue.enqueue('A')
# # # myQueue.enqueue('B')
# # # myQueue.enqueue('C')


# # # Add elements using loop
# # elements = ['A', 'B', 'C', 'D', 'E']

# # for element in elements:
# #     myQueue.enqueue(element)


# # print("Queue",myQueue.queue)
# # print("Queye Peek Element",myQueue.peek())
# # print("Queue Size",myQueue.size())
    
# class Node:
#   def __init__(self, data):
#     self.data = data
#     self.next = None

# class Queue:
#   def __init__(self):
#     self.front = None
#     self.rear = None
#     self.length = 0

#   def enqueue(self, element):
#     new_node = Node(element)
#     if self.rear is None:
#       self.front = self.rear = new_node
#       self.length += 1
#       return
#     self.rear.next = new_node
#     self.rear = new_node
#     self.length += 1

#   def dequeue(self):
#     if self.isEmpty():
#       return "Queue is empty"
#     temp = self.front
#     self.front = temp.next
#     self.length -= 1
#     if self.front is None:
#       self.rear = None
#     return temp.data

#   def peek(self):
#     if self.isEmpty():
#       return "Queue is empty"
#     return self.front.data

#   def isEmpty(self):
#     return self.length == 0

#   def size(self):
#     return self.length

#   def printQueue(self):
#     temp = self.front
#     while temp:
#       print(temp.data, end=" -> ")
#       temp = temp.next
#     print()

# # Create a queue
# myQueue = Queue()

# myQueue.enqueue('A')
# myQueue.enqueue('B')
# myQueue.enqueue('C')

# print("Queue: ", end="")
# myQueue.printQueue()
# print("Peek: ", myQueue.peek())
# print("Dequeue: ", myQueue.dequeue())
# print("Queue after Dequeue: ", end="")
# myQueue.printQueue()
# print("isEmpty: ", myQueue.isEmpty())
# print("Size: ", myQueue.size())


# finding the lowes values from linked list

class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def findLowestValue(head):
  minValue = head.data
  currentNode = head.next
  while currentNode:
    if currentNode.data < minValue:
      minValue = currentNode.data
    currentNode = currentNode.next
  return minValue

node1 = Node(0)
node2 = Node(-11)
node3 = Node(0)
node4 = Node(0)
node5 = Node(0)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

print("The lowest value in the linked list is:", findLowestValue(node1))