# Python exercises

Exercises and examples from my first Python course (spring 2026), organised by lecture. They cover
everything from basic input/output and control flow to file handling and NumPy.

## Contents

| Folder | Topics |
| --- | --- |
| `lecture_01` | Variables, strings, numbers, user input, a first class |
| `lecture_02` | Conditionals, `match`/`case`, `while` and `for` loops |
| `lecture_03` | Functions, `*args`/`**kwargs`, Caesar cipher, prime numbers, palindromes |
| `lecture_04` | Lists: indexing, slicing, list operations, random lists |
| `lecture_05` | Dictionaries, sets, `Counter`, dice simulation, anagrams, Scrabble scores |
| `lecture_06` | Reading and writing files, CSV validation, log parsing, `logging` |
| `lecture_07` | NumPy arrays, dtypes and element-wise operations |
| `lecture_08` | Dot product and vector norms |
| `lecture_09` | Transposing, indexing, slicing and boolean masks |
| `MandatoryAssignment` | Data for the mandatory assignment, provided by the course (the full solution is in [Python-Mandatory-Assignment](https://github.com/peterdaae/Python-Mandatory-Assignment)) |

`naming_conventions.py` sums up the PEP 8 naming rules used throughout.

## Running

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Each file is a standalone script. Run it as a module from the repository root:

```bash
python -m lecture_03.caesar_cipher
python -m lecture_06.csv_cleaner
```

The scripts in `lecture_06` read from `lecture_06/data/` and write their results to
`lecture_06/output/`.

## Tests

```bash
python -m unittest discover -s tests -t .
```

## Credits

The exercises follow the lectures in the Python programming course at Kristiania. Some examples
are based on the lecture material.
