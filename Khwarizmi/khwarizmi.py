words = 100
days = 1
while words < 1000:
    words -= words * 0.02
    words += 30
    days += 1
print(f"Day {days}: {round(words, 1)} words")