
def client(conn,addr):
    while(True):
        
        data = conn.recv(1024) 
        msg = data.decode().strip() 

        if msg=='exit':
            break

        conn.sendall(b"+PONG\r\n")

    conn.close()
