import sys

from ft_filter import ft_filter


def main():
    argv = sys.argv
    argc = len(argv)

    try:
        assert argc == 3

        n = int(argv[2])
        words = argv[1].split()

        filtered = list(ft_filter(lambda x: len(x) > n, words))
        print(filtered)

    except Exception:
        print("AssertionError: the arguments are bad")


if __name__ == "__main__":
    main()
