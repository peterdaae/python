"""Element-wise vector operations with NumPy column vectors."""

import numpy as np


def main() -> None:
    u = np.array([1, 2, 3, 4]).reshape(-1, 1)
    v = np.array([10, 20, 30, 40]).reshape(-1, 1)

    print("u + v:\n", u + v)
    print("u - v:\n", u - v)
    print("2u:\n", 2 * u)
    print("u squared:\n", u**2)


if __name__ == "__main__":
    main()
