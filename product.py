import time
start=time.perf_counter

n = input("Enter the No: ")  
print(n)

product = 1
for i in n:  
    product *= int(i)  

print("Product of digits:", product)
end = time.perf_counter()
print("Time taken:", end - start())
print("End of program")
