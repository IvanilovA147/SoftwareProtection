def caesar_cipher_ukrainian(text, key, decrypt=False):
    alphabet = "абвгґдеєжзийіїклмнопрстуфхцчшщьюя"
    result = ""

    for char in text:
        lower = char.lower()
        if lower in alphabet:
            index = alphabet.index(lower)
            if decrypt:
                new_index = (index - key) % len(alphabet)
            else:
                new_index = (index + key) % len(alphabet)

            new_char = alphabet[new_index]
            if char.isupper():
                new_char = new_char.upper()
            result += new_char
        else:
            result += char
    return result


text = "Дякуйте що не Юля"
key = 9

encrypted = caesar_cipher_ukrainian(text, key)
decrypted = caesar_cipher_ukrainian(encrypted, key, decrypt=True)


print(f"Текст для шифрування з ключем {key} = {text}")
print(f"Зашифрований текст: {encrypted}")
print(f"Розшифрований текст: {decrypted}")
