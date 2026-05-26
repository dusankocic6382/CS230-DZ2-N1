import socket
import threading

def handle_client(conn, addr):
    print(f"Client conn : {addr}")
    with conn:
        while True:
            poruka = conn.recv(1024).decode()
            if not poruka:
                break
            log = f"[{addr}] {poruka}"
            print(log)


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 8080))
server.listen()
print("Server upa")

while True:
    conn, addr = server.accept()
    t = threading.Thread(target=handle_client, args=(conn, addr))
    t.start()