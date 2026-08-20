import random

#1
roll_no = "1024160002"
digits = [int(x) for x in roll_no]
L = [x * 10 for x in digits]
print("L:", L)

L.append(50)
print(L)

L.insert(2, 60)
print(L)

L.remove(50)
print(L)

L.pop()
print(L)

L.sort()
print(L)

L.sort(reverse=True)
print(L)
print(L[:3])
print(L[-3:])

average = sum(L) / len(L)
for x in L:
    if x > average:
        print(x)

#2
scores = tuple(L[:8])

highest = max(scores)
lowest = min(scores)
print("Highest:", highest, "Index:", scores.index(highest), "Lowest:", lowest, "Count:", scores.count(lowest))

reversed_scores = list(reversed(scores))
print(reversed_scores)

score = int(input("Enter a score: "))
if score in scores:
    print(scores.index(score))
else:
    print("Not in scores")


try:
    scores[0] = 100
except TypeError as e:
    print("Error:", e)

first, second, *remaining = scores
print("First:", first, "Second:", second, "Remaining:", remaining)

#3
random.seed(int(roll_no))
numbers = [random.randint(100, 900) for _ in range(100)]

odd = [x for x in numbers if x % 2 != 0]
even = [x for x in numbers if x % 2 == 0]

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

primes = [x for x in numbers if is_prime(x)]

print(len(odd))
print(len(even))
print(len(primes))
print(primes)

most_frequent = max(set(numbers), key=numbers.count)
print(most_frequent)
print(numbers.count(most_frequent))

#4
A = {x * 7 for x in digits[:8]}
B = {x * 9 for x in digits[:8]}

print(A)
print(B)

print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(B.difference(A))
print(A.symmetric_difference(B))

print(A.issubset(B))
print(B.issuperset(A))

X = int(input("Enter X: "))
A.discard(X)
print(A)

# Q5

my_dict = {
    "name": "Mankiat",
    "roll_no": "1024160002",
    "branch": "CSED",
    "age": 20,
    "city": "Your City"
}

my_dict["location"] = my_dict.pop("city")

my_dict["cgpa"] = 9

my_dict["age"] = int(my_dict["age"]) + 1

dict1 = my_dict.copy()
dict2 = my_dict.copy()

dict1.pop("branch")


for key, value in my_dict.items():
    print(key, "→", value)

if "email" in my_dict:
    print(my_dict["email"])
else:
    print("Email not found")

friend_dict = {
    "name": "Rahul",
    "roll_no": "102416015",
    "branch": "CSED",
    "age": 20,
    "city": "Delhi"
}

merged_dict = {**my_dict, **friend_dict}
print(merged_dict)


string_dict = {key:value for key,value in my_dict.items() if isinstance(value, str)}
print(string_dict)
