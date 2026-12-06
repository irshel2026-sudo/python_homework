KEYBOARD_ROWS = ("qwertyuiop", "asdfghjkl", "zxcvbnm")


def build_cipher_maps() -> tuple[dict[str, str], dict[str, str]]:
    """ქმნის დაშიფვრის და განშიფვრის სიმბოლოთა შესაბამისობის ლექსიკონებს."""
    encrypt_map = {}
    decrypt_map = {}
    for row in KEYBOARD_ROWS:
        row_len = len(row)
        for idx, char in enumerate(row):
            shifted_char = row[(idx + 1) % row_len]
            encrypt_map[char] = shifted_char
            decrypt_map[shifted_char] = char
    return encrypt_map, decrypt_map


def transform_text(text: str, action: str) -> str:
    """შიფრავს (action='e') ან შიფრისგან ათავისუფლებს (action='d') ტექსტს."""
    encrypt_map, decrypt_map = build_cipher_maps()
    mapping = encrypt_map if action == "e" else decrypt_map
    return "".join(mapping.get(ch, ch) for ch in text)


if __name__ == "__main__":
    while True:
        action = input("Enter action (e/d): ")
        if action in ("e", "d"):
            break
        print("Invalid action. Please enter 'e' or 'd'.")

    text = input("Enter text: ")
    print(transform_text(text, action))
