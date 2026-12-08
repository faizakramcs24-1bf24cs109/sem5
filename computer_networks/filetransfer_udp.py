import socket
import threading
from pathlib import Path

folder = Path("server_files")
folder.mkdir(exist_ok=True)

(folder / "udp_sample.txt").write_text(
    "Welcome to UDP socket programming."
)

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", 0))
server.settimeout(10)

address = server.getsockname()
CHUNK_SIZE = 1024

def server_program():
    try:
        data, addr = server.recvfrom(2048)
        filename = data.decode()
        path = folder / filename

        if not path.is_file():
            server.sendto(b"NOT_FOUND", addr)
            return

        content = path.read_bytes()

        chunks = [
            content[i:i+CHUNK_SIZE]
            for i in range(0, len(content), CHUNK_SIZE)
        ]

        metadata = f"OK {len(content)} {len(chunks)}"
        server.sendto(metadata.encode(), addr)

        while True:
            request, addr = server.recvfrom(2048)

            if request == b"DONE":
                break

            index = int(request)
            server.sendto(chunks[index], addr)

    except socket.timeout:
        print("Server timeout")

    finally:
        server.close()


def client_program():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.settimeout(2)

        filename = "udp_sample.txt"

        print("Requested file:", filename)

        client.sendto(filename.encode(), address)

        response, addr = client.recvfrom(2048)

        if response == b"NOT_FOUND":
            print("File not found")
            return

        status, size, count = response.decode().split()

        content = b""

        for i in range(int(count)):
            client.sendto(str(i).encode(), address)
            data, addr = client.recvfrom(2048)
            content += data

        client.sendto(b"DONE", address)

        if len(content) == int(size):
            Path("received_" + filename).write_bytes(content)

            print("File received successfully")
            print("Bytes received:", len(content))
            print("File contents:", content.decode())
        else:
            print("File size verification failed")


thread = threading.Thread(target=server_program)
thread.start()

try:
    client_program()
except socket.timeout:
    print("Client timeout")

thread.join()
