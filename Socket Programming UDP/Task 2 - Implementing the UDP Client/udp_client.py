from socket import *

# Server configurations using its specific Port number :

specificServerPort = 12000   # Giving the value 12000 as specific port of the server
serverIPAddress = "0.0.0.0"   # This will listen to all interfaces 

serverIPAddress_maria = "10.0.0118"   # This will listen to my other machine acting as a server on the same network 


# Let's create a UDP Socket : 
udpClientSocket = socket(AF_INET, SOCK_DGRAM)

# Let's send a message to the server at its specific port number and IP address :
client_message = input(" Please enter a message in lowercase : ")

udpClientSocket.sendto(client_message.encode(),(serverIPAddress, specificServerPort))


#	Receive a response from the server :

response_message, server_address = udpClientSocket.recvfrom(2048)


#	Print the response  :

print(" The response coming from the server is : \n\t\t",response_message.decode())

# This line closes the socket. The process then terminates:
udpClientSocket.close()



