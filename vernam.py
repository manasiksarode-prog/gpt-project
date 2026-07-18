text = input("Enter text: ").upper()
key = input("Enter key: ").upper()
cipher = ""
for i in range(len(text)):
    p = ord(text[i]) - 65
    k = ord(key[i % len(key)]) - 65 
    c = (p + k) % 26
    cipher += chr(c + 65)  

print("Cipher:", cipher)
