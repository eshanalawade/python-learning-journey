# prime
def is_prime(n):
    for i in range(2,n-1):
        if (n%i==0):
            print("not prime no.")
            return

    print(" prime no.")

n=int(input("enter no."))
is_prime(n)