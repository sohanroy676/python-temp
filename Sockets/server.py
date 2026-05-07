import socket, threading

HEADER = 64
PORT = 5050
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
FORMAT = "utf-8"
DISCONNECT = "!DISCONNECT"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

def handle_client(conn, addr):
	print(f"<SERVER> New connections, {addr} connected")

	connected = True
	while connected:
		msg_len = conn.recv(HEADER).decode(FORMAT)
		if msg_len:
			msg_len = int(msg_len)
			msg = conn.recv(msg_len).decode(FORMAT)

			if msg == DISCONNECT:
				connected = False
			
			print(f"<SERVER> {addr} : {msg}")
			conn.send("Msg sent".encode(FORMAT))

	conn.close()

def start():
	server.listen()
	print(f"<SERVER> Listening on {SERVER}")
	while True:
		conn, addr = server.accept()
		thread = threading.Thread(target=handle_client, args=(conn, addr))
		thread.start()
		print(f"<SERVER> Active Connections : {threading.activeCount()-1}")

print("<SERVER> Strarting the server...")
start()