# Honeypot

A basic TCP honeypot written in Python. Listens on a port, accepts incoming connections, records the source address and any data sent, and writes each event to a log file.

## What it does
- Binds and listens on a chosen port (default 9999)
- Accepts connections continuously
- Captures the connecting address and the raw data sent
- Appends a timestamped entry to honeypot_log.txt for each connection

## How to run
python honeypot.py

Then connect to it from another terminal to test:
curl http://127.0.0.1:9999

Stop it with Ctrl+C.

## Notes
Runs on 127.0.0.1 (localhost) by default. A honeypot is a defensive, observe-only tool — only run one on machines and networks you own or have permission to use.

## What I learned
- The difference between connecting (client) and binding/listening/accepting (server)
- How accept() blocks until a connection arrives, and returns both the connection and the source address
- Reading raw bytes from a socket with recv(), and what an HTTP request looks like on the wire
- Appending to a log file, and how relative paths resolve from the working directory

## Built as part of my BSc Computer Science with Cyber Security
