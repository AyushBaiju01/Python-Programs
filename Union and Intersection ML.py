def union_intersection(lst1, lst2):
    union = list(set(lst1)|set(lst2))
    intersection = list(set(lst1)&set(lst2))
    return union, intersection

list1 = []
list2 = []

a = int(input("Enter the no of elements in list1:"))
print("Enter the elements of list1:")
for i in range(0, a):
    m = int(input(":"))
    list1. append(m)

b = int(input("Enter the no of elements in list2:"))
print("Enter the elements of list2:")
for i in range(0, b):
    n = int(input(":"))
    list2. append(n)

print("Original Sets:")
print(list1)
print(list2)
print("\n")

result = union_intersection(list1, list2)
print("Union of Sets:")
print(sorted(result[0]))
print("\n")
print("Intersection of Sets:")
print(sorted(result[1]))