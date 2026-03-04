from socket import *
from datetime import datetime

# Server configurations using its specific Port number :

specificPort = 12000   # Giving the value 12000 as specific port of the server


# Let's create a UDP Socket : 
udpServerSocket = socket(AF_INET, SOCK_DGRAM)

# Let's bind it to a specific server port : 
udpServerSocket.bind(("", specificPort))


# Let's display the specific port :
print(f"\n\t UDP Server is running on port {specificPort}..Specific Port, sucessfully set \n")


print("The server is ready to receive")

while True:
# Let's continuously listen for messages received from clients :
    message, clientIPAddress = udpServerSocket.recvfrom(2048)

# Let's continuously decode the listened message :
    decoded_message = message.decode()

 # Add timestamp to response
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    response = f"Server received: '{decoded_message}' at {timestamp}"

# Let's  send response back to the client :
    udpServerSocket.sendto(decoded_message.encode(), clientIPAddress)
