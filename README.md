# Py Recap

A small Python project containing basic arithmetic functions and unit tests.

## Features

- Multiply two numbers.
- Divide two numbers.
- Raise `ZeroDivisionError` naturally when dividing by zero.

## Project Structure

```text
Py_recap/
├── src/
│   └── main.py
├── tests/
│   └── tests_main.py
└── README.md
```

## Requirements

- Python 3.8 or newer
- Optional: `pytest`

## Installation

Clone or download the project, then open a terminal in the project directory:

```powershell
cd C:\Users\DELL\Desktop\Py_recap
```

No external dependencies are required for `unittest`.

To use pytest:

```powershell
python -m pip install pytest
```

## Usage

Import the functions from the source module:

```python
from src.main import divide, multiply

print(multiply(2, 3))  # 6
print(divide(6, 2))    # 3.0
```

Run the example directly:

```powershell
python src/main.py
```

## Running Tests

Using unittest:

```powershell
python -m unittest tests/tests_main.py
```

Or run the test file directly:

```powershell
python tests/tests_main.py
```

Using pytest:

```powershell
python -m pytest tests/tests_main.py -q
```
