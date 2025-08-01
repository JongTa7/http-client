import socket

print("\n📬 Created by @JongTa — 💉🧪🐞 Happy Hacking!\n")

# User input
target_host = input("Target Host : ")
target_port = int(input("Target Port : "))
print()

# Create a socket object
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect the client
client.connect((target_host, target_port))

# Build the HTTP request with user input
request = f"GET / HTTP/1.1\r\nHost: {target_host}\r\n\r\n"
client.send(request.encode())  # encode string to bytes

# Receive some data
response = client.recv(4096)

print(response.decode())
client.close()
