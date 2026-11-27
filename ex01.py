import D1530821_math as M1
k = int(input("Enter a number to check if it's prime: "))
if M1.isPrime(k):
    print(f"{k} is a prime number.")
else:
    print(f"{k} is not a prime number.")
