import os


def ft_tqdm(lst: range) -> None:
    """
    Reproduce the tqdm progress bar behavior.

    Displays a progress bar in the terminal that updates as iteration
    proceeds through the given range.

    Args:
        lst: A range object to iterate over.

    Yields:
        Each item from the input range.
    """
    total = len(lst)
    for i, item in enumerate(lst, 1):
        pct = i / total
        try:
            cols = os.get_terminal_size().columns
        except OSError:
            cols = 80
        prefix = f"{int(pct * 100):3d}%|"
        suffix = f"| {i}/{total}"
        bar_len = cols - len(prefix) - len(suffix) - 2
        if bar_len < 1:
            bar_len = 1
        filled = int(bar_len * pct)
        if filled < bar_len:
            bar = '=' * filled + '>'
            bar = bar.ljust(bar_len)
        else:
            bar = '=' * (bar_len - 1) + '>'
        print(f"{prefix}[{bar}]{suffix}", end='\r', flush=True)
        yield item
    print()


def main():
    """Entry point for Loading module."""
    pass


if __name__ == "__main__":
    main()
