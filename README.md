Adaptive Decrypter CLI 🛡️

An adaptive, lightweight Python command-line utility designed to automatically analyze, detect, and decode encoded strings. The tool runs validation checks on the input data, eliminating the need to guess the encoding format manually.

Perfect for CTF competitions, quick log analysis, and everyday cybersecurity automation tasks.
Key Features

    Smart Auto-Detection: The script automatically pipes the input string through built-in validation functions to determine the correct format.

    Multi-Format Support: Out-of-the-box decoding for three widely used encoding types:

        Base64

        Hexadecimal (Hex)

        Binary

    Interactive CLI: Simple and clean user experience via standard console input, delivering instant decryption results.

    Zero Dependencies: Written in pure Python using only built-in modules. No pip install required, keeping it lightweight and secure.

How It Works

The core logic relies on a sequential validation pipeline. When you provide an input string, the script evaluates it using specific criteria:

    is_binary() Check: Validates if the string consists purely of 0 and 1 characters.

    is_hex() Check: Verifies if the string matches valid hexadecimal notation.

    is_base64() Check: Tests if the string adheres to Base64 structural and padding rules.

Once a specific validator returns True, the script triggers the corresponding decoding function and outputs the plaintext result.
Installation & Usage

    Clone the repository:
    git clone https://github.com/m00ncakes-dot/Adaptive-decrypter-cli.git
    
    Navigate to the project directory:
    cd Adaptive-decrypter-cli

    Run the utility:
    python main.py
    requires rich snd pyfiglet installed

Roadmap (Future Updates)

    [ ] Implement asynchronous stream processing using asyncio.

    [ ] Add support for reading and decrypting data directly from files.

    [ ] Expand the list of supported ciphers and encoding formats.