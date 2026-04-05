# Simple Playfair (5x5 matrix) implementation
def generate_matrix(key):
    key = "".join(dict.fromkeys(key.upper().replace("J","I")))
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    matrix = []
    for c in key+alphabet:
        if c not in matrix:
            matrix.append(c)
    return [matrix[i*5:(i+1)*5] for i in range(5)]

def preprocess_text(text):
    text = text.upper().replace("J","I").replace(" ","")
    processed = ""
    i=0
    while i < len(text):
        processed += text[i]
        if i+1<len(text):
            if text[i]==text[i+1]:
                processed += "X"
                i+=1
            else:
                processed += text[i+1]
                i+=2
        else:
            i+=1
    if len(processed)%2!=0:
        processed+="X"
    return processed

def encrypt(text,key):
    matrix = generate_matrix(key)
    text = preprocess_text(text)
    result = ""
    for i in range(0,len(text),2):
        a,b = text[i],text[i+1]
        ra,ca = [(r,c) for r,row in enumerate(matrix) for c,ch in enumerate(row) if ch==a][0]
        rb,cb = [(r,c) for r,row in enumerate(matrix) for c,ch in enumerate(row) if ch==b][0]
        if ra==rb:
            result += matrix[ra][(ca+1)%5]+matrix[rb][(cb+1)%5]
        elif ca==cb:
            result += matrix[(ra+1)%5][ca]+matrix[(rb+1)%5][cb]
        else:
            result += matrix[ra][cb]+matrix[rb][ca]
    return result

def decrypt(text,key):
    matrix = generate_matrix(key)
    result = ""
    for i in range(0,len(text),2):
        a,b = text[i],text[i+1]
        ra,ca = [(r,c) for r,row in enumerate(matrix) for c,ch in enumerate(row) if ch==a][0]
        rb,cb = [(r,c) for r,row in enumerate(matrix) for c,ch in enumerate(row) if ch==b][0]
        if ra==rb:
            result += matrix[ra][(ca-1)%5]+matrix[rb][(cb-1)%5]
        elif ca==cb:
            result += matrix[(ra-1)%5][ca]+matrix[(rb-1)%5][cb]
        else:
            result += matrix[ra][cb]+matrix[rb][ca]
    return result