# udp_server.py

from socket import *
from datetime import datetime


# Server configurations using its specific Port number :

specificPort = 12000   # Giving the value 12000 as specific port of the server
SERVER_IP = "0.0.0.0"   # Listen on all available interfaces
BUFFER_SIZE = 2048

def main():
    # Let's create a UDP Socket : 
    udpServerSocket = socket(AF_INET, SOCK_DGRAM)

    # Bind socket to IP and Port
    udpServerSocket.bind((SERVER_IP, specificPort))

    # Let's display the specific port :
    print(f"\n\t UDP Server is running on port {specificPort}..Specific Port, sucessfully set \n")
    print("\n\t\tThe server is ready to receive.......\n")

    while True:
        try:

            # Let's continuously listen for messages received from clients :
            message, clientIPAddress = udpServerSocket.recvfrom(BUFFER_SIZE)

            
            # Let's continuously decode the listened message :
            decoded_message = message.decode()

            print(f"\n\t Received from {clientIPAddress}: {decoded_message}")

            # Add timestamp to response
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            response = f"\n\t Server received: '{decoded_message}' at {timestamp}"

            # Let's  send response back to the client :
            udpServerSocket.sendto(response.encode(), clientIPAddress)

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()