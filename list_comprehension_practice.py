

squares_even = [x**2 for x in range(20) if x % 2 == 0]
print("Squares of even numbers:", squares_even)


matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [item for row in matrix for item in row]
print("Flattened matrix:", flattened)


words = ["apple", "banana", "cherry", "date"]
capitalized = [w.capitalize() for w in words]
long_words = [w for w in words if len(w) > 5]
print("Capitalized words:", capitalized)
print("Words longer than 5 letters:", long_words)


names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]
name_score = [f"{n}: {s}" for n, s in zip(names, scores)]
print("Name and score pairs:", name_score)

index_word = {i: w for i, w in enumerate(words)}
print("Index to word dictionary:", index_word)

chars = "abracadabra"
vowels = {c for c in chars if c in 'aeiou'}
print("Vowels in string:", vowels)


table = [[i * j for j in range(1, 6)] for i in range(1, 6)]
print("Multiplication table:")
for row in table:
    print(row)


numbers = [2, 4, 6, 8, 10]
all_even = all([n % 2 == 0 for n in numbers])
print("All numbers are even:", all_even)

# 9. List comprehension with lambda and map
squared = list(map(lambda x: x**2, range(10)))
print("Squares using map and lambda:", squared)

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
primes = [x for x in range(2, 50) if is_prime(x)]
print("Primes between 2 and 50:", primes)
