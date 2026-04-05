from utils import modinv

def encrypt(text, a, b):
    result = ""
    for c in text:
        if c.isalpha():
            x = ord(c)-65
            result += chr((a*x + b)%26 +65)
        else:
            result += c
    return result

def decrypt(text, a, b):
    result = ""
    a_inv = modinv(a,26)
    for c in text:
        if c.isalpha():
            x = ord(c)-65
            result += chr((a_inv*(x-b))%26 +65)
        else:
            result += c
    return result