#1
for i in range(3):
    print("Mankirat Singh")


#2.1
a = 1
b = 2
c = 3

print(f"Sum: {a+b+c}")

#2.2
a = "Hello"
b = " World"
c = "!"

print(f"Concatinated: {a+b+c}")

#4.1
for i in range(1, 10):
    print(f"{i} x 7: {7*i}")

for i in range(1, 10):
    print(f"{i} x 9: {9*i}")


#4.2
n = int(input("Table of: "))
for i in range(1, 11):
    print(f"{i} x {n}: {n*i}")

#4.3
n = int(input("Numbers up till: "))
sum = 0
for i in range(n):
    sum += i

print(f"Sum: {sum}")

#5.1
a = int(input("No. 1: "))
b = int(input("No. 2: "))
c = int(input("No. 3: "))

print(f"Max: {max(a, max(b, c))}")

#5.2
n = int(input("n: "))
sum = 0
for i in range(1, n):
    if i % 7 == 0 and i % 9 == 0:
        sum += i

print(f"Sum of numbers div. by 7 and 9: {sum}")

#5.3
n = int(input("n: "))
sum = 0
for x in range(1, n):
    flag = 1
    for i in range(2, int(x**0.5)):
        if x % i == 0:
            flag = 0
            break
    if flag == 1:
        sum += x

print(f"Sum of primes: {sum}")

#6.1
def addOdd(n):
    for i in range(1, n+1):
        if i % 2:
            print(i)

n = int(input("n: "))
print("Odd numbers: ")
addOdd(n)

#6.2
def addPrime(n):
    sum = 0
    for x in range(1, n):
        flag = 1
        for i in range(2, int(x**0.5)):
            if x % i == 0:
                flag = 0
                break
        if flag == 1:
            sum += x

    print(f"Sum of primes: {sum}")

n = int(input("n: "))
addPrime(n)
