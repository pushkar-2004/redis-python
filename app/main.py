import socket  # noqa: F401
import platform
import threading
from client_connection import client

def main():

    server_socket = socket.create_server(("localhost", 6379))
    
    while(True):

        conn,addr = server_socket.accept()
        print(f'Connected to new client with address {addr}')
        t = threading.Thread(
            target=client,
            args=(conn,addr)
        )
        t.start()


if __name__ == "__main__":
    main()
