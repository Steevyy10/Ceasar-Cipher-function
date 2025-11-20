def caesar_cipher(text, shift):
    result = ""

    for char in text:
        # Only shift letters
        if char.isalpha():          
            base = ord('A') if char.isupper() else ord('a')
            # Shift and wrap using modulo
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result += new_char
        else:
            result += char          # Leave punctuation, spaces, numbers untouched

    return result
print(caesar_cipher("My name is Steeve 123", 5))
