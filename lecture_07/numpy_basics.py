"""NumPy array basics: creating arrays, dtypes and array attributes."""

import numpy as np


def main() -> None:
    integers = np.array([1, 2, 3])
    floats = np.array([1.0, 2.5, 3.0])
    print(integers, integers.dtype)  # dtype is inferred, e.g. int64
    print(floats, floats.dtype)  # float64

    explicit = np.array([1, 2, 3], dtype=np.float32)
    print(explicit, explicit.dtype)

    print("shape:", explicit.shape)  # (3,)
    print("ndim:", explicit.ndim)  # 1
    print("size:", explicit.size)  # 3
    print("itemsize:", explicit.itemsize, "bytes")  # 4 for float32
    print("nbytes:", explicit.nbytes)  # 12


if __name__ == "__main__":
    main()
