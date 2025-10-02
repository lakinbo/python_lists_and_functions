# name = "Allan"
# print(name)

students = ["Joe", "Troy", "Anthony", "Nataysha"]

print("The first student is ",students[0])

#Python allows mixed data types in a list (array)
mixed = ["Alice", 25, True, 3.142]

#To print/select the last item in a list
print(mixed[-1])

#To print/select the second to the last item in a list
print(mixed[-2])

print(f"The mixed list has {len(mixed)} items")

try:
    print(mixed[6])
except IndexError as e:
    print("Error: ", e)

numbers = [1,2,3]

#Change an existing element
numbers[1] = 20
print("After change ", numbers)

# Add to end of list
numbers.append(4)
print("After append:", numbers)

# Insert at specific position
numbers.insert(1, 2)
print("After insert:", numbers)

# Remove the last element
popped_num = numbers.pop()
print("After pop:", numbers)

# To remove specific item
numbers.remove(20)
print("After remove:", numbers)

# To remove by index
numbers.pop(1)
print("After pop(1):", numbers)