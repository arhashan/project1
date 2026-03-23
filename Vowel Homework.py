Question = input("Enter a word where all the letters are capital: ")
count = 0

for char in Question:
    if char in "AEIOU":
        count += 1

print(count)