
def vernam_cipher(text, key):
    result = ""
    for i in range(len(text)):
        t = ord(text[i]) - 65
        k = ord(key[i]) - 65
        c = (t ^ k) % 26
        result += chr(c + 65)
    return result