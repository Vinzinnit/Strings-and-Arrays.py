# make a list to store strings
strings = []

# number of strings to input
count = int(input("Enter 5: "))

# scan strings
for i in range(count):
    user_input = input(f"Enter string #{i + 1}: ")
    strings.append(user_input)

# sort
strings.sort()

# print shi
print("\nSorted strings: ")
for s in strings:
    print(s)
