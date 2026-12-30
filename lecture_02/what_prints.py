"""A short 'what does this print?' exercise on comparison with negation."""


def main() -> None:
    n = 1
    m = -1
    # -m is 1, so `n < -m` is `1 < 1`, which is False: the else branch prints m (-1).
    if n < -m:
        print(n)
    else:
        print(m)


if __name__ == "__main__":
    main()
