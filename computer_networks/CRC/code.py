def crc(data):
    generator = "10001000000100001"
    data = list(data)

    for i in range(len(data) - 16):
        if data[i] == '1':
            for j in range(17):
                data[i+j] = str(int(data[i+j]) ^
                                int(generator[j]))

    return ''.join(data[-16:])


data = "1"

remainder = crc(data + "0" * 16)
codeword = data + remainder

print("Original data:", data)
print("CRC:", remainder)
print("Transmitted codeword:", codeword)

received = codeword

print("Received codeword:", received)

if crc(received) == "0" * 16:
    print("No error detected")
else:
    print("Error detected")
