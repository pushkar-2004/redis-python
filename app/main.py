import socket  # noqa: F401
import platform

def main():
    print("Logs from your program will appear here!")

    if platform.system()=="Windows":
        server_socket = socket.create_server(("localhost", 6379))
    else:
        server_socket = socket.create_server(("localhost", 6379),reuse_port=True)

    conn,addr = server_socket.accept() # wait for client

    while(True):
        data = conn.recv(1024) # 1024 is the maximum bytes it can receive
        # print(data)
        msg = data.decode().strip() # message is in bytes so decode
        print(repr(msg))
        if msg=='exit':
            break
        # print(msg)
        conn.sendall(b"+PONG\r\n")

    conn.close()


if __name__ == "__main__":
    main()
