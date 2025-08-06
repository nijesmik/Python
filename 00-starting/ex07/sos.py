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
    """
    Encodes a text to Morse code.

    Args:
        text (str): input value

    Raises:
        AssertionError: if the text contains non-alphanumeric characters

    Returns:
        str: encoded Morse code
    """

    text = text.upper()

    assert sum(1 for c in text if c.isalnum() or c.isspace()) == len(text)

    return " ".join(NESTED_MORSE[c] for c in text)


def main():
    """
    Main logic for this project.
    Get input values and check validations, and throws exceptions.
    Vaild text will be checked by 'encode_to_morse' function.

    Args:
        None

    Raises:
        AssertionError: invalid number of arguments
        AssertionError: invalid type of argument (not a string)

    Returns:
        None
    """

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
