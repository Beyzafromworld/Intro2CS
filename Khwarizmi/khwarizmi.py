words = 100
days = 1
while words < 1000:
    words -= words * 0.02
    words += 30
    days += 1
print(f"Day {days}: {round(words, 1)} words")

prices = [23, 3, 21, 2, 50, 10]
total = 0
count_above_10 = 0
for price in prices:
    print(price)
    total += price
    if price > 10:
        count_above_10 += 1
print(f"Total: {total}, Average: {total / len(prices)}")
print(f"Count above 10: {count_above_10}")
