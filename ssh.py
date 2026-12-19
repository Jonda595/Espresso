import socket
import network

wlan = network.WLAN(network.STA_IF)
print(wlan.ifconfig()[0])

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))

print(s.getsockname()[0])

s.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 8080))
server.listen(5)

print("Listening on port 8080")

while True:
    conn, addr = server.accept()
    print("Client:", addr)

    data = conn.recv(1024)
    print("Received:", data)
    
    response = exec(data.decode())

    conn.send(response.encode())
    conn.close()
