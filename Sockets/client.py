import socket

HEADER = 64
PORT = 5050
FORMAT = "utf-8"
DISCONNECT = "!DISCONNECT"
SERVER = "192.168.1.7"
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

def send(msg):
	message = msg.encode(FORMAT)
	msg_len = len(message)
	send_len = str(msg_len).encode(FORMAT)
	send_len += b' ' * (HEADER - len(send_len))
	client.send(send_len)
	client.send(message)
	print(client.recv(2048))

send("Hello World!")
send(DISCONNECT)