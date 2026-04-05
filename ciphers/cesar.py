def encrypt(text, k):
    result = ""
    for c in text:
        if c.isalpha():
            result += chr((ord(c)-65 + k)%26 + 65)
        else:
            result += c
    return result

def decrypt(text, k):
    return encrypt(text, -k)