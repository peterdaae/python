"""Caesar cipher: shift letters by a fixed amount, leaving other characters unchanged."""

ALPHABET_SIZE = 26


def shift_char(ch: str, shift: int) -> str:
    if ch.isupper():
        base = ord("A")
    elif ch.islower():
        base = ord("a")
    else:
        return ch
    return chr(base + (ord(ch) - base + shift) % ALPHABET_SIZE)


def encode(text: str, shift: int = 3) -> str:
    return "".join(shift_char(ch, shift) for ch in text)


def decode(text: str, shift: int = 3) -> str:
    return encode(text, -shift)


def main() -> None:
    message = "Hello, World!"
    encoded = encode(message)
    print(f"Original: {message}")
    print(f"Encoded:  {encoded}")
    print(f"Decoded:  {decode(encoded)}")


if __name__ == "__main__":
    main()
