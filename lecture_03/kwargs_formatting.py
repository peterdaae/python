"""Format keyword arguments as a sentence or as a list."""


def as_sentence(**fields: object) -> str:
    return ", ".join(f"{key} is {value}" for key, value in fields.items())


def as_lines(**fields: object) -> str:
    return "\n".join(f"{key}: {value}" for key, value in fields.items())


def main() -> None:
    print(as_sentence(name="Peter", language="Python"))
    print(as_lines(name="Peter", language="Python"))


if __name__ == "__main__":
    main()
