"""Vector math in NumPy: dot product and vector norm."""

import numpy as np


def main() -> None:
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])

    # The @ operator is equivalent to np.dot for 1-D arrays: 1*4 + 2*5 + 3*6 = 32
    print(f"a · b = {a @ b}")
    print(f"np.dot(a, b) = {np.dot(a, b)}")
    print(f"|a| = {np.linalg.norm(a):.3f}")


if __name__ == "__main__":
    main()
