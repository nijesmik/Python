import sys

NESTED_MORSE = {
    " ": "/",
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
}


def encode(text: str) -> str:
    text = text.upper()

    assert sum(1 for c in text if c.isalnum() or c.isspace()) == len(text)

    return " ".join(NESTED_MORSE[c] for c in text)


def main():
    argv = sys.argv
    argc = len(argv)

    try:
        assert argc == 2

        text = argv[1]
        encoded_text = encode(text)
        print(encoded_text)

    except AssertionError:
        print("AssertionError: the argument is bad")


if __name__ == "__main__":
    main()
