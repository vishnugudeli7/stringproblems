# 1
n = 1234
total = 0

while n > 0:
    total += n % 10
    n //= 10

print(total)


# 2
n = 1234
rev = 0

while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n //= 10

print(rev)


# 3
n = 12345
count = 0

while n > 0:
    count += 1
    n //= 10

print(count)


# 4
n = 17

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# 5
n = 13
prime = True

if n < 2:
    prime = False
else:
    for i in range(2, n):
        if n % i == 0:
            prime = False
            break

print("Prime" if prime else "Not Prime")


# 6
n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print(fact)


# 7
n = 12

for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")

print()


# 8
n = 121
temp = n
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

if n == rev:
    print("Palindrome")
else:
    print("Not Palindrome")


# 9
n = 153
temp = n
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")


# 10
a = 12
b = 18

while b:
    a, b = b, a % b

print(a)