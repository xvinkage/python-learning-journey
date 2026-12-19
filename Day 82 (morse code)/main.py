from morse_data import MORSE_CODE_DICT


def string_to_convert():
    text = input("Enter a word or phrase: ")
    return text.upper()


def text_to_morse(text):
    encoded_text = []
    unsupported_char = []
    for char in text:
        if char in MORSE_CODE_DICT:
            encoded_text.append(MORSE_CODE_DICT[char])
        else:
            unsupported_char.append(char)
    if unsupported_char:
        print(f"The following characters are unsupported and couldnt be encoded {" ".join(unsupported_char)}")
    return " ".join(encoded_text)

def decode_morse(morse):
    pass

def main():
    text = string_to_convert()
    print(text_to_morse(text))


if __name__ == "__main__":
    main()