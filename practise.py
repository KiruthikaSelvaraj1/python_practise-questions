# ==========================================
# PYTHON
# ==========================================


# 1. TWO SUM
print("\n1. TWO SUM")

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter elements separated by space: ").split()))[:n]

target = int(input("Enter target: "))

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            print("Indices:", i, j)


# ==========================================
# 2. PALINDROME NUMBER
# ==========================================

print("\n2. PALINDROME NUMBER")

x = int(input("Enter a number: "))

original = x
reverse = 0

while x > 0:
    digit = x % 10
    reverse = reverse * 10 + digit
    x = x // 10

if original == reverse:
    print("True")
else:
    print("False")


# ==========================================
# 3. DUPLICATE ELEMENT
# ==========================================

print("\n3. DUPLICATE ELEMENT")

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter elements separated by space: ").split()))[:n]

duplicate = False

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == nums[j]:
            duplicate = True

if duplicate:
    print("True")
else:
    print("False")


# ==========================================
# 4. PRIME NUMBER
# ==========================================

print("\n4. PRIME NUMBER")

n = int(input("Enter a number: "))

count = 0

for i in range(1, n + 1):
    if n % i == 0:
        count = count + 1

if count == 2:
    print("Prime")
else:
    print("Not Prime")


# ==========================================
# 5. SECOND LARGEST DISTINCT ELEMENT
# ==========================================

print("\n5. SECOND LARGEST")

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter elements separated by space: ").split()))[:n]

largest = nums[0]
second = None

for i in range(1, len(nums)):

    if nums[i] > largest:
        second = largest
        largest = nums[i]

    elif nums[i] != largest:

        if second is None or nums[i] > second:
            second = nums[i]

if second is None:
    print(-1)
else:
    print("Second largest:", second)


# ==========================================
# 6. STRING PALINDROME
# ==========================================

print("\n6. STRING PALINDROME")

s = input("Enter a string: ")

new = ""

for ch in s:
    if ch.isalnum():
        new = new + ch.lower()

reverse = ""

for ch in new:
    reverse = ch + reverse

if new == reverse:
    print("True")
else:
    print("False")


# ==========================================
# 7. FIBONACCI NUMBER CHECK
# ==========================================

print("\n7. FIBONACCI NUMBER CHECK")

n = int(input("Enter a number: "))

a = 0
b = 1
found = False

while a <= n:

    if a == n:
        found = True
        break

    c = a + b
    a = b
    b = c

if found:
    print("Fibonacci number")
else:
    print("Not a Fibonacci number")


# ==========================================
# 8. FIND MISSING CUBE
# ==========================================

print("\n8. FIND MISSING CUBE")

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter elements separated by space: ").split()))[:n]

for i in range(1, n + 2):

    cube = i * i * i

    if cube not in nums:
        print("Missing number:", cube)
        break


# ==========================================
# 9. EVEN / ODD LIST PROCESSING
# ==========================================

print("\n9. EVEN / ODD LIST PROCESSING")

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter elements separated by space: ").split()))[:n]
result = []

for i in nums:

    if i % 2 == 0:
        result.append(i // 2)
    else:
        result.append(i * 2)

print("Result:", result)


# ==========================================
# 10. FIBONACCI EVEN INDEX
# ==========================================

print("\n10. FIBONACCI EVEN INDEX")

n = int(input("Enter number of Fibonacci numbers: "))

a = 0
b = 1

for i in range(n):

    if i % 2 == 0:
        print(a, end=" ")

    c = a + b
    a = b
    b = c

print()


# ==========================================
# 11. MOVE ZEROS TO END
# ==========================================

print("\n11. MOVE ZEROS TO END")

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter elements separated by space: ").split()))[:n]
new = []

zero_count = 0

for i in nums:

    if i == 0:
        zero_count = zero_count + 1
    else:
        new.append(i)

for i in range(zero_count):
    new.append(0)

print("Result:", new)


# ==========================================
# 12. PAIRS WITH TARGET SUM
# ==========================================

print("\n12. PAIRS WITH TARGET SUM")

n = int(input("Enter number of elements: "))
nums = list(map(int, input("Enter elements separated by space: ").split()))[:n]

target = int(input("Enter target: "))

for i in range(len(nums)):

    for j in range(i + 1, len(nums)):

        if nums[i] + nums[j] == target:
            print(nums[i], nums[j])


# ==========================================
# 13. SINGLE DIGIT PERFECT SQUARE COUNT
# ==========================================

print("\n13. PERFECT SQUARE COUNT")

n = input("Enter a number: ")

count = 0

for digit in n:

    if digit == "1" or digit == "4" or digit == "9":
        count = count + 1

print("Count:", count)


# ==========================================
# 14. NUMBER PATTERN
# ==========================================

print("\n14. NUMBER PATTERN")

n = int(input("Enter a number: "))

for i in range(n, 0, -1):

    for j in range(i, 0, -1):
        print(j, end=" ")

    print()


# ==========================================
# 15. PRIME NUMBER - SECOND VERSION
# ==========================================

print("\n15. PRIME NUMBER - SECOND VERSION")

n = int(input("Enter a number: "))

prime = True

if n <= 1:
    prime = False

for i in range(2, n):

    if n % i == 0:
        prime = False
        break

if prime:
    print("Prime")
else:
    print("Not Prime")


# ==========================================

# ==========================================