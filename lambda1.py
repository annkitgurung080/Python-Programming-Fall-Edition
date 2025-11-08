L = [4, 8, 9, 21, 24, 33, 40, 18, 27]

result = list(filter(lambda x: x > 20 and x % 3 == 0, L))
print(result)
