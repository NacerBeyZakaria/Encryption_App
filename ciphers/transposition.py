# ================= CLEAN TEXT =================
def clean_text(text):
    return text.upper().replace(" ", "")


# ================= KEY ORDER =================
def get_key_order(key):
    key = key.upper()
    sorted_key = sorted(list(key))

    order = []
    for k in key:
        index = sorted_key.index(k)
        order.append(index)
        sorted_key[index] = None  # avoid duplicates issue

    return order


# ================= BUILD TABLE =================
def build_table(text, key):
    text = clean_text(text)
    cols = len(key)
    rows = (len(text) + cols - 1) // cols

    table = [["" for _ in range(cols)] for _ in range(rows)]

    idx = 0
    for r in range(rows):
        for c in range(cols):
            if idx < len(text):
                table[r][c] = text[idx]
                idx += 1
            else:
                table[r][c] = "X"  # padding

    return table


# ================= ENCRYPT =================
def encrypt(text, key):
    text = clean_text(text)
    key_order = get_key_order(key)
    table = build_table(text, key)

    read_order = sorted(range(len(key_order)), key=lambda x: key_order[x])

    result = ""
    for col in read_order:
        for row in table:
            result += row[col]

    return result


# ================= DECRYPT =================
def decrypt(cipher, key):
    cipher = clean_text(cipher)
    key_order = get_key_order(key)

    cols = len(key)
    rows = (len(cipher) + cols - 1) // cols

    table = [["" for _ in range(cols)] for _ in range(rows)]

    read_order = sorted(range(len(key_order)), key=lambda x: key_order[x])

    idx = 0
    # fill columns
    for col in read_order:
        for r in range(rows):
            if idx < len(cipher):
                table[r][col] = cipher[idx]
                idx += 1

    # read rows
    result = ""
    for r in range(rows):
        for c in range(cols):
            result += table[r][c]

    return result