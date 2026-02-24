num = int(input("Input number: "))

sqrt = int(num**0.5) #* math.sqrt might be better 

is_prime = True

for i in range(sqrt, num):
    if num % i == 0:
        is_prime = False
        break

print(f"{num} is a prime number") if is_prime else print(f"{num} is NOT a prime number")