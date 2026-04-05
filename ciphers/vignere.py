def encrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for c in text:
        if c.isalpha():
            k = ord(key[key_index % len(key)]) - 65
            result += chr((ord(c)-65 + k)%26 +65)
            key_index += 1
        else:
            result += c
    return result

def decrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for c in text:
        if c.isalpha():
            k = ord(key[key_index % len(key)]) - 65
            result += chr((ord(c)-65 - k)%26 +65)
            key_index += 1
        else:
            result += c
    return result