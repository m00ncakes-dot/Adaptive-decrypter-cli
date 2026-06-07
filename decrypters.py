import base64

#Base64 Encode

def base64_decode(encoded_input):
    try:
        bytes_input = base64.b64decode(encoded_input.encode("utf-8"))
        decoded_input = bytes_input.decode("utf-8")
        return decoded_input
    except:
        return None

#Hex decode

def hex_decode(encoded_input):
    try:
        bytes_decode = bytes.fromhex(encoded_input)
        decoded_input = bytes_decode.decode("utf-8")
        return decoded_input
    except:
        return None

#Binary decode

def binary_decode(encoded_input):
    result = []
    chunks = encoded_input.split()
    try:
        for chunk in chunks:
            number = int(chunk, 2)
            char = chr(number)
            result.append(char)

        return "".join(result)
    except:
        return None
