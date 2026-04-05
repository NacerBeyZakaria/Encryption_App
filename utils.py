def gcd(a,b):
    while b:
        a,b = b, a%b
    return a

def modinv(a,m):
    # Returns x such that (a*x)%m=1
    a = a % m
    for x in range(1,m):
        if (a*x)%m==1:
            return x
    raise ValueError("No modular inverse")