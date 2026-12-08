GENERATOR = "10001000000100001"

def crc(data):
    data = list(data)

    for i in range(len(data) - 16):
        if data[i] == '1':
            for j in range(17):
                data[i+j] = str(int(data[i+j]) ^ int(GENERATOR[j]))

    return ''.join(data[-16:])


data = input("Enter binary data: ")

remainder = crc(data + "0" * 16)
codeword = data + remainder

print("CRC:", remainder)
print("Transmitted codeword:", codeword)

received = input("Enter received codeword: ")

if crc(received) == "0" * 16:
    print("No error detected")
else:
    print("Error detected")
