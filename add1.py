import time
start = time.perf_counter()
n = 1234
total = (n // 1000) + ((n % 1000) // 100) + ((n % 100) // 10) + (n % 10)
print(total)
end = time.perf_counter()
print("Time taken:", end - start)


