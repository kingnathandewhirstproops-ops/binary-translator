# Binary Translator

A Python tool for converting English text to 8-bit binary code and back.

## Features

- **Text to Binary**: Convert any English text to space-separated 8-bit binary
- **Binary to Text**: Decode 8-bit binary back to readable text
- **Interactive CLI mode**: Menu-driven for quick use
- **File mode**: Read from and write to files via command-line arguments

## Installation

```bash
git clone https://github.com/kingnathandewhirstproops-ops/binary-translator.git
cd binary-translator
```

No dependencies required beyond Python 3.6+.

## Usage

### Interactive mode

```bash
python binary_translator.py
```

### File mode

```bash
# Text to binary
python binary_translator.py --mode t2b --input plain.txt --output encoded.txt

# Binary to text
python binary_translator.py --mode b2t --input encoded.txt --output decoded.txt
```

## License

MIT License - see [LICENSE](LICENSE) for details.
