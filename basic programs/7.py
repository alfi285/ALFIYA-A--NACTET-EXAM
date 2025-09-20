#vowels count in a string

s = input("Enter a string: ").lower()
vowels = "aeiou"
count = {}

for char in s:
    if char in vowels:
        count[char] = count.get(char, 0) + 1


for v in vowels:
    count[v] = count.get(v, 0)

print("Vowel count in the given string:")
for v in vowels:
    print(f"{v}: {count[v]}")
