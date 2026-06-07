from decrypters import base64_decode, hex_decode, binary_decode
from detectors import is_base64, is_hex, is_binary
from ui import *



while True:
    print_banner()
    encoded_input = input("Paste encrypted text here: ")

    results = {
        "Base64": base64_decode(encoded_input) if is_base64(encoded_input) else None,
        "Hex": hex_decode(encoded_input) if is_hex(encoded_input) else None,
        "Binary": binary_decode(encoded_input) if is_binary(encoded_input) else None
    }
    print_results(results)
