"""NumPy transposing, indexing, slicing and boolean masks."""

import numpy as np


def main() -> None:
    # Transpose: (samples=3, features=4) becomes (4, 3)
    x = np.arange(12).reshape(3, 4)
    print(f"x shape {x.shape}, x.T shape {x.T.shape}")

    a = np.arange(12).reshape(3, 4)
    print("a[0, 1]    =", a[0, 1])  # row 0, column 1
    print("a[0, :]    =", a[0, :])  # first row
    print("a[:, 2]    =", a[:, 2])  # third column
    print("a[1:3, 1:4] =\n", a[1:3, 1:4])  # submatrix

    # Boolean masks select (or modify) the elements that match a condition.
    z = np.array([0.1, 0.7, 0.2, 0.9])
    print("z > 0.5:", z[z > 0.5])
    z[z < 0.3] = 0.0
    print("small values set to 0:", z)

    row = np.array([[1, 2, 3]])  # shape (1, 3)
    print(row, row.shape)
    print(row.T, row.T.shape)  # shape (3, 1)


if __name__ == "__main__":
    main()
