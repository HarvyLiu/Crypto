import base64

# Step 1: The given hex string
hex_str = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"

# Step 2: Convert hex → bytes
byte_data = bytes.fromhex(hex_str)

# Step 3: Convert bytes → Base64
base64_encoded = base64.b64encode(byte_data)

# Step 4: Convert bytes to a printable string
print(base64_encoded.decode())

