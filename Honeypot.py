import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 9999

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))

print("Honeypot bound to port", PORT)

s.listen(5)
print("listening on port", PORT, "- waiing for connection...")

while True:
    conn, addr = s.accept()
    print("connection received from", addr)

    data = conn.recv(1024)

    with open("honeypot_log.txt", "a") as log:
        log.write(str(datetime.now()) + " " + str(addr)+ " sent : "+ str(data) + "\n")

        conn.close()
s.close()