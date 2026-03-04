from socket import *

# Server configurations using its specific Port number :

specificServerPort = 12000   # Giving the value 12000 as specific port of the server
serverIPAddress = "0.0.0.0"   # This will listen to all interfaces 

serverIPAddress_maria = "10.0.0118"   # This will listen to my other machine acting as a server on the same network 


# Let the server create a TCP Socket : 

tcpServerSocket = socket(AF_INET, SOCK_STREAM)

#  We associate the server port number, serverPort, with this socket:

tcpServerSocket.bind((serverIPAddress, specificServerPort))

# This line has the server listen for TCP connection requests from the client. 
# The parameter specifies the maximum number of queued connections (at least 1)

tcpServerSocket.listen(1)

#	Print that the server is up and runnig  :

print(" \n\t The server is up and running and ready to receive..... \n")

while True:
    # Let's create a new socket in the server dedicated to a particular client :
    connectionSocket, addr = tcpServerSocket.accept()
    sentence = connectionSocket.recv(1024).decode()
    capitalizedSentence = sentence.upper()
    connectionSocket.send(capitalizedSentence.encode())

    # This line closes the socket. The process then terminates:
    connectionSocket.close()




