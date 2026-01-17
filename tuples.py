# Tuples In The Pyhton :- 

# Empty set
s = set()

# Set with values
numbers = {1, 2, 3, 4}
print(numbers)


nums = {1, 2, 2, 3, 4, 4}
print(nums)   # Output: {1, 2, 3, 4}

s = {1, 2, 3}
s.add(4)
print(s)

s = {1, 2, 3}
s.add(4)
print(s)

s = {1, 2}
s.update([3, 4, 5])
print(s)

s = {1, 2, 3, 4}

s.remove(3)   # Error if element not found
s.discard(5)  # No error
s.pop()       # Removes random element
print(s)

s = {10, 20, 30}

print(20 in s)   # True
print(40 in s)   # False

a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)

s.add(x)              # Add element
s.remove(x)           # Remove element (error if not found)
s.discard(x)          # Remove element (no error)
s.clear()             # Remove all elements
len(s)                # Size of set

lst = [1, 2, 2, 3, 4]
unique = set(lst)
print(unique)

fs = frozenset([1, 2, 3])
print(fs)

fs = frozenset([1, 2, 3])
print(fs)

students = {"Ram", "Shyam", "Aman"}
passed = {"Aman", "Ram"}

print("Failed Students:", students - passed)
