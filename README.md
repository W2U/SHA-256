# SHA-256

A Python implementation of the SHA-256 hashing algorithm, built without external
dependencies. The repository is divided into two parts:

- `Suhaila` handles UTF-8 encoding, message padding, block parsing, and message
  schedule generation.
- `Muhammed` creates the SHA-256 constants, performs 64 compression rounds per
  block, and formats the final 256-bit digest.

This project is intended for learning and demonstration. For security-sensitive
applications, use Python's standard-library `hashlib.sha256()` instead.

## Features

- Computes SHA-256 hashes for text entered interactively.
- Processes UTF-8 text correctly.
- Supports multi-block messages.
- Uses only the Python standard library.
- Exposes `Suhaila` and `Muhammed` classes for direct use.

## Requirements

- Python 3

## Run from the terminal

From the repository directory:

```bash
python3 SHA256.py
```

Enter a message when prompted:

```text
Enter the message you want to encrypt it: abc
```

The result includes the first 64 primes and initial hash values as part of the
demonstration, followed by the input and digest:

```text
SHA-256 : ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

## Use as a Python module

```python
from SHA256 import Muhammed

digest = Muhammed().sha256("abc")
print(digest)
```

Output:

```text
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

The `Muhammed` constructor prints the primes and initial hash values. This is
part of the current implementation and also occurs when calling `sha256()`.

## How it works

1. `Suhaila.text_to_binary()` converts the UTF-8 text to a bit string.
2. `Suhaila.pad_binary()` appends `1`, zero bits, and the original message
   length as a 64-bit value.
3. `Suhaila.parse_blocks()` divides the padded message into 512-bit blocks.
4. `Suhaila.message_schedule()` expands each block into 64 32-bit words.
5. `Muhammed.hash_calculation()` initializes the eight SHA-256 state variables
   and compresses every block.
6. `Muhammed.final_output()` joins the eight state values as a 64-character
   hexadecimal digest.

## Main classes and methods

| Name | Purpose |
| --- | --- |
| `Suhaila.rotr(x, n)` | Rotates a 32-bit integer right by `n` bits |
| `Suhaila.text_to_binary(text)` | Encodes text as UTF-8 and returns its binary representation |
| `Suhaila.pad_binary(bits)` | Applies SHA-256 message padding |
| `Suhaila.parse_blocks(padded_bits)` | Splits padded bits into 512-bit blocks |
| `Suhaila.message_schedule(block)` | Creates 64 expanded words for one block |
| `Suhaila.preprocess(text)` | Runs the complete preparation step |
| `Muhammed.sha256(text)` | Returns the 64-character hexadecimal SHA-256 digest |
| `Muhammed.hash_calculation(text)` | Returns the eight 32-bit final hash values |
| `Muhammed.final_output(h)` | Formats hash values as hexadecimal |
