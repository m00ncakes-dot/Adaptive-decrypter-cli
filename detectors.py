import base64


def is_hex(encrypted_input):
        encrypted_input = encrypted_input.lower()
        if " " in encrypted_input:
            return False
        if set(encrypted_input) <= set("0123456789abcdef"):
            return True
        else:
            return False

def is_binary(encrypted_input):
    chunks = encrypted_input.split()
    if all(len(chunk) == 8 for chunk in chunks):
        result = all(set(chunk) <= set("01") for chunk in chunks)
        return result
    else:
        return False

def is_base64(encrypted_input):
    try:
        encrypted_input = base64.b64decode(encrypted_input, validate=True)
        return True
    except:
        return False

