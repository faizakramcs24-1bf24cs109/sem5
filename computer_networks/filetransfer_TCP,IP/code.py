import socket
from pathlib import Path

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))
server.listen(5)

print("Server listening on port 5000")

folder = Path("server_files").resolve()
folder.mkdir(exist_ok=True)

while True:
    conn, addr = server.accept()
    print("Connected by:", addr)

    with conn:
        filename = conn.makefile("rb").readline().decode().strip()
        path = (folder / filename).resolve()

        if path.parent == folder and path.is_file():
            conn.sendall(b"OK\n")
            conn.sendall(path.read_bytes())
            print("Sent file:", filename)
        else:
            conn.sendall(b"NOT_FOUND\nFile not found")
