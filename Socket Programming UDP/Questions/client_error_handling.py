# 'udp_client.py' with error handling implementation :

from socket import *

# Server configurations using its specific Port number :

specificServerPort = 12000   # Giving the value 12000 as specific port of the server
serverIPAddress = "0.0.0.0"   # This will listen to all interfaces 
serverIPAddress_maria_server = "10.0.0.118"   # This will listen to my other machine acting as a server on the same network 

BUFFER_SIZE = 2048

def main():
    # Let's create a UDP Socket : 
    udpClientSocket = socket(AF_INET, SOCK_DGRAM)

    try:
        while True:
            # Let's request a message from the client :
            client_message = input(" Please enter a message (type 'exit' to quit) : ")

            if client_message.lower() == "exit":
                break

            # Let's send the typed message to the server at its specific port number and IP address :
            udpClientSocket.sendto(client_message.encode(),(serverIPAddress, specificServerPort))

            #	Receive a response from the server :

            response_message, server_address = udpClientSocket.recvfrom(BUFFER_SIZE)

            #	Print the response  :

            print(" The response coming from the server is : \n\t\t",response_message.decode())

    except Exception as e:
        print(f"Error: {e}")

    finally:
        # This line closes the socket. The process then terminates:
        udpClientSocket.close()

if __name__ == "__main__":
    main()