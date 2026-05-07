import socket, threading

HEADER = 4
PORT = 5050
SERVER = socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
FORMAT = "utf-8"
DISCONNECT = "!DISCONNECT"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)

def recv(conn):
	msg_len = conn.recv(HEADER).decode(FORMAT)
	if msg_len:
		msg_len = int(msg_len)
		msg = conn.recv(msg_len).decode(FORMAT)
	return msg

def send(conn, msg):
	message = msg.encode(FORMAT)
	msg_len = len(message)
	send_len = str(msg_len).encode(FORMAT)
	send_len += b' ' * (HEADER - len(send_len))
	conn.send(send_len)
	conn.send(message)


def handle_client(conn, addr):
	print(f"<SERVER> New connections, {addr} connected")

	connected = True
	while connected:
		msg = recv(conn)

		if msg == DISCONNECT:connected = False

		elif msg == "HI":startedConns[connections.index(conn)] = True
		
		print(f"<SERVER> {addr} : {msg}")
		if startedConns[0] and startedConns[1]:
			if msg != DISCONNECT or msg != "HI":
				try:msg = int(msg)
				except:
					if msg == "WIN":
						index = connections.index(conn)
						send(startedConns[(index+1)%2], "LOSE")
				else:
					send(startedConns[(index+1)%2], str(msg))

	conn.close()

connections = []
startedConns = [False, False]

def start():
	server.listen()
	print(f"<SERVER> Listening on {SERVER}")
	while len(connections) < 1:
		conn, addr = server.accept()
		connections.append(conn)
		thread = threading.Thread(target=handle_client, args=(conn, addr))
		thread.start()
		print(f"<SERVER> Active Connections : {threading.activeCount()-1}")

