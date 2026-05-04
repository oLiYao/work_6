from functools import reduce


print("=== Завдання 1 — map ===")
numbers = [1, 2, 3, 4, 5]

# через lambda
squares = list(map(lambda x: x * x, numbers))
doubles = list(map(lambda x: x * 2, numbers))
strings = list(map(lambda x: str(x), numbers))


# через функции
def square(x):
    return x * x


def double(x):
    return x * 2


def to_str(x):
    return str(x)


squares_f = list(map(square, numbers))
doubles_f = list(map(double, numbers))
strings_f = list(map(to_str, numbers))

print(squares)
print(doubles)
print(strings)
print(squares_f)
print(doubles_f)
print(strings_f)

print("\n=== Завдання 2 — filter ===")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = list(filter(lambda x: x % 2 == 0, numbers))
greater_5 = list(filter(lambda x: x > 5, numbers))
div_3 = list(filter(lambda x: x % 3 == 0, numbers))

print(evens)
print(greater_5)
print(div_3)

print("\n=== Завдання 3 — reduce ===")
numbers = [1, 2, 3, 4, 5]

sum_all = reduce(lambda acc, x: acc + x, numbers, 0)
product = reduce(lambda acc, x: acc * x, numbers, 1)
maximum = reduce(lambda acc, x: acc if acc > x else x, numbers)
minimum = reduce(lambda acc, x: acc if acc < x else x, numbers)

print(sum_all, product, maximum, minimum)

print("\n=== Завдання 4 — map + filter ===")
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = list(
    map(
        lambda x: x * x,
        filter(lambda x: x % 2 == 0, numbers),
    )
)

print(result)  # [4,16,36,64]

print("\n=== Завдання 5 — pipeline ===")
numbers = [1, 2, 3, 4, 5, 6]

result = reduce(
    lambda acc, x: acc + x,
    map(
        lambda x: x * 10,
        filter(lambda x: x > 2, numbers),
    ),
    0,
)

print(result)

print("\n=== Завдання 6 — users ===")
users = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 35},
    {"name": "Charlie", "age": 30},
]

names = list(map(lambda u: u["name"], users))
older_30 = list(filter(lambda u: u["age"] > 30, users))
avg_age = sum(map(lambda u: u["age"], users)) / len(users)

print(names)
print(older_30)
print(avg_age)

print("\n=== Завдання 7 — форматування ===")
users = [{"name": "Alice", "age": 25}]

result = list(map(lambda u: f"{u['name']} ({u['age']})", users))
print(result)

print("\n=== Завдання 8 — orders ===")
orders = [
    {"id": 1, "items": [100, 200]},
    {"id": 2, "items": [50, 50, 50]},
]

order_totals = list(map(lambda o: sum(o["items"]), orders))
total_sum = sum(order_totals)
max_order = max(orders, key=lambda o: sum(o["items"]))

print(order_totals)
print(total_sum)
print(max_order)

print("\n=== Завдання 9 — flatten ===")
data = [[1, 2], [3, 4], [5]]

flat = reduce(lambda acc, x: acc + x, data)
print(flat)

print("\n=== Завдання 10 — слова ===")
words = ["apple", "banana", "kiwi"]

upper = list(map(lambda w: w.upper(), words))
long_words = list(filter(lambda w: len(w) > 4, words))
total_chars = sum(map(len, words))

print(upper)
print(long_words)
print(total_chars)

print("\n=== Завдання 11 — sales ===")
sales = [100, 200, 300, 400]

discounted = list(map(lambda x: x * 0.9, sales))
avg = sum(sales) / len(sales)
max_sale = max(sales)

print(discounted)
print(avg)
print(max_sale)

print("\n=== Завдання 12 — products ===")
products = [
    {"name": "A", "price": 100},
    {"name": "B", "price": 200},
    {"name": "C", "price": 300},
]

discounted = list(
    map(
        lambda p: {**p, "price": p["price"] * 0.8},
        products,
    )
)

filtered = list(filter(lambda p: p["price"] > 150, discounted))
names = list(map(lambda p: p["name"], filtered))

print(names)

print("\n=== Завдання 13 — pipeline system ===")


def run_pipeline(data, steps):
    for step in steps:
        data = step(data)
    return data


# пример
transactions = [
    {"amount": 100, "currency": "USD"},
    {"amount": 200, "currency": "EUR"},
    {"amount": 150, "currency": "USD"},
]


def filter_usd(data):
    return list(filter(lambda t: t["currency"] == "USD", data))


def convert_to_uah(data):
    return list(map(lambda t: t["amount"] * 40, data))


def sum_pipeline_values(data):
    return sum(data)


result = run_pipeline(transactions, [filter_usd, convert_to_uah, sum_pipeline_values])

print(result)
