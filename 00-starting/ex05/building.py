import sys


def main():
    """
    Main logic for this project.
    Get input values and check validations, and throws exceptions.
    Vaild text will be checked by 'analyze_text' function.

    Args:
        None

    Raises:
        AssertionError: invalid number of arguments
        EOFError: eof (file ended) error will be passed
        KeyboardInterrupt: interrupted by keyboard will be passed

    Returns:
        None
    """

    argv = sys.argv
    argc = len(argv)

    try:
        assert argc <= 2, "more than one argument is provided"

        if argc == 2:
            text = argv[1]
        else:
            print("What is the text to count?", end="\n")
            text = sys.stdin.readline()

        characters = len(text)
        upper_letters = sum(1 for c in text if c.isupper())
        lower_letters = sum(1 for c in text if c.islower())
        punctuation_marks = sum(1 for c in text if not c.isalnum() and not c.isspace())
        digits = sum(1 for c in text if c.isdigit())
        spaces = sum(1 for c in text if c.isspace())

        print(f"The text contains {characters} characters:")
        print(f"{upper_letters} upper letters")
        print(f"{lower_letters} lower letters")
        print(f"{punctuation_marks} punctuation marks")
        print(f"{spaces} spaces")
        print(f"{digits} digits")

    except KeyboardInterrupt:  # Ctrl+C
        pass
    except EOFError:  # Ctrl+D
        pass
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
