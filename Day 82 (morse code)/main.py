from morse_data import MORSE_CODE_DICT, DECODE_MORSE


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
        print(f"The following characters are unsupported and couldnt be encoded {' '.join(unsupported_char)}")
    return " ".join(encoded_text)


def decode_message(morse):
    decoded_text = []
    unsupported_char = []
    for char in morse.split(" "):
        if char == "":
            continue
        elif char in DECODE_MORSE:
            decoded_text.append(DECODE_MORSE[char])
        else:
            unsupported_char.append(char)
    if unsupported_char:
        print(f"The following characters are unsupported and couldnt be encoded {' '.join(unsupported_char)}")
    return "".join(decoded_text)


def encode_or_decode():
    choice = input("Enter 'M' to convert to morse code or 'D' to decode a message: ").upper()
    if choice == 'M':
        message = string_to_convert()
        print(text_to_morse(message))
    elif choice == 'D': 
        message = string_to_convert()
        print(decode_message(message))
    else:
        print("Invalid choice")



def main():
    working = True
    while working:
        choice = input("Would you like to use this program? Enter 'Y' or 'N': ").upper()
        if choice == 'Y':
            encode_or_decode()
        elif choice == 'N':
            working = False
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
