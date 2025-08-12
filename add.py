import time
n = input("Enter the No: ")

start = time.perf_counter()

print(n)
print(len(n))
total = 0
i = 0
while i < len(n):
    total += int(n[i])
    i += 1
print("Sum of digits:", total)
end = time.perf_counter()
print("Time taken:", end - start)