from collections import Counter

def decrypt_freq(text):
    text = text.upper().replace(" ","")
    freq_order = "ETAOINSHRDLCUMWFGYPBVKJXQZ" # English
    counted = Counter(c for c in text if c.isalpha())
    letters_by_freq = [x[0] for x in counted.most_common()]
    mapping = {letters_by_freq[i]: freq_order[i] for i in range(min(len(freq_order),len(letters_by_freq)))}
    return "".join(mapping.get(c,c) for c in text)