import socket
import network
import io
from contextlib import redirect_stdout

wlan = network.WLAN(network.STA_IF)
print(wlan.ifconfig()[0])

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 8080))
server.listen(5)

print("Listening on port 8080")

while True:
    try:
        conn, addr = server.accept()
        print("Client:", addr)
    
        data = conn.recv(1024)
        print("Received:", data)
        
        output = io.StringIO()

        with redirect_stdout(output):
            exec(data.decode())
        
        response = output.getvalue()

        conn.send(response.encode())
        conn.close()
    except:
        print("Error")
        print(data)
        print(type(data))
        print(response)
        print(type(response))
        conn.close()
