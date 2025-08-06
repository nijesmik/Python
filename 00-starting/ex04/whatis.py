import sys


def check_parity(num: int) -> str:
    return "I'm Odd." if num % 2 else "I'm Even."


def main():
    argv = sys.argv
    argc = len(argv)

    try:
        assert argc <= 2, "more than one argument is provided"

        if argc == 2:
            print(check_parity(int(argv[1])))

    except ValueError:
        print("AssertionError: argument is not an integer")
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
