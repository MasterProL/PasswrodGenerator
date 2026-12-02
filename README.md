# Password Generator

A simple command-line password generator written in Python. It can generate passwords from letters and optionally include numbers and special characters. When numbers or special characters are enabled, the generated password is guaranteed to contain at least one of each selected character type.

## Requirements

- Python 3

No third-party packages are required.

## Getting Started

Clone the repository and change into the project directory:

```bash
git clone https://github.com/MasterProL/PasswrodGenerator.git
cd PasswrodGenerator
```

Run the generator with:

```bash
python3 main.py
```

## Usage

The program prompts you for three options:

1. Password length
2. Whether to include numbers
3. Whether to include special characters

Example:

```text
Enter the number of length for password: 12
Do you wanna have numbers (y/n): y
Do you wanna have special symbols/characters (y/n): y
The generated password:  X7!m...
```

Enter `y` to enable an option or `n` to disable it. Other responses are interpreted as `n`.

## Project Structure

```text
.
├── main.py
└── README.md
```

- `main.py` contains the password generation logic and command-line prompts.
- `README.md` documents setup and usage.

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make and test your changes.
4. Submit a pull request.

