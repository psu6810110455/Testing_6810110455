def caesar_cipher(s, k):
    res = ""
    k = k % 26
    for char in s:
        if 'a' <= char <= 'z':
            # Rotate lowercase
            base = ord('a')
            res += chr((ord(char) - base + k) % 26 + base)
        elif 'A' <= char <= 'Z':
            # Rotate uppercase
            base = ord('A')
            res += chr((ord(char) - base + k) % 26 + base)
        else:
            # Leave other symbols as is
            res += char
    return res
