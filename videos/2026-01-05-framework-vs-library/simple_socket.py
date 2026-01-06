import socket

server = socket.socket()
server.bind(("localhost", 8080))
server.listen(1)

print("Waiting for connection...")

client_socket, client_addr = server.accept()

print("Client address:", client_addr)
print("Client socket:", client_socket)

request = client_socket.recv(1024)
print("Request received:")
print(request.decode())

client_socket.sendall(b"HTTP/1.1 200 OK\n\nHello!")

client_socket.close()