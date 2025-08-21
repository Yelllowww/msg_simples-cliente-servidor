import socket
import threading
#SERVIDOR

HOST = '192.168.15.3'  
PORT = 65433

def receive(conn):
  while True:
    data = conn.recv(1024)
    if not data:
      break
    print(data.decode())

def send(conn):
  while True:
    resposta = input()
    conn.sendall(resposta.encode())

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor escutando em {HOST}:{PORT}")

    conn, addr = s.accept()
    with conn:
        print(f"Conectado a: {addr}")
        sender = threading.Thread(target=send, args=(conn,))
        receiver = threading.Thread(target=receive, args=(conn,))
        sender.start()
        receiver.start()
        receiver.join()
        sender.join()        