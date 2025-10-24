# single link list
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

a = Node(7)
b = Node(10)
c = Node(2)
a.next = b
b.next = c
c.next = a
currentnode = a
print(currentnode.data,end='-->')
start = a
lowest = a.data
currentnode = currentnode.next
while currentnode != start:
    if lowest > currentnode.data:
        lowest = currentnode.data
    print(currentnode.data,end = "-->")
    currentnode = currentnode.next
print("null")
print(lowest)

#double link list

# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
#         self.previous = None

# a = Node("a")
# b = Node("b")
# c = Node("c")
# d = Node("d")

# a.next = b
# b.next = c
# c.next = d
# d.next = a
# d.previous = c
# c.previous = b
# b.previous = a
# a.previous = d

# currentnode = a
# print(currentnode.data,end='-->')
# start = a
# currentnode = currentnode.next
# while currentnode != start:
#     print(currentnode.data,end = "-->")
#     currentnode = currentnode.next
# print("null")

# currentnode = d
# print(currentnode.data,end="-->")
# start = d
# currentnode = currentnode.previous

# while currentnode != start:
#     print(currentnode.data,end = "-->")
#     currentnode = currentnode.previous
# print("null")

