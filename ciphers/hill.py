import numpy as np
from utils import modinv

def encrypt(text,key_matrix):
    n = int(len(key_matrix)**0.5)
    if n*n != len(key_matrix):
        raise ValueError("Key matrix must be square")
    text = text.upper().replace(" ","")
    if len(text)%n!=0:
        text += "X"*(n - len(text)%n)
    key_matrix = np.array(key_matrix).reshape((n,n))
    result=""
    for i in range(0,len(text),n):
        vec = np.array([ord(c)-65 for c in text[i:i+n]])
        enc = key_matrix.dot(vec)%26
        result += "".join([chr(int(x)+65) for x in enc])
    return result

def decrypt(text,key_matrix):
    n = int(len(key_matrix)**0.5)
    if n*n != len(key_matrix):
        raise ValueError("Key matrix must be square")
    key_matrix = np.array(key_matrix).reshape((n,n))
    det = int(round(np.linalg.det(key_matrix))) %26
    det_inv = modinv(det,26)
    key_matrix_inv = det_inv * np.round(np.linalg.inv(key_matrix)*det).astype(int)%26
    result=""
    text = text.upper()
    for i in range(0,len(text),n):
        vec = np.array([ord(c)-65 for c in text[i:i+n]])
        dec = key_matrix_inv.dot(vec)%26
        result += "".join([chr(int(round(x)) +65) for x in dec])
    return result