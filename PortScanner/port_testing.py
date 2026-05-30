import socket

s = socket.socket()
print("Socket is created")

#Reserve a port on my computer
port = 1234

#passing empty string means the server listen to incoming connection
s.bind(('', port))
print(f'socket is binding to {port}')

# listening to 5 sockets
s.listen(5)
print ("socket is listening")

while True :
    c, addr = s.accept()
    print(f'Got connection from {addr}')

    #sending a message to the client. encoding to send byte type
    c.send("thanks for connecting".encode())

    c.close()

    break