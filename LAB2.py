import socket
import threading
#CLIENTE

HOST = '192.168.15.3'  
PORT = 65433

def send(s):
  while True:
    mensagem = input()
    s.sendall(mensagem.encode())

def receive(s):
  while True:
    data = s.recv(1024)
    if not data:
      break
    print(data.decode())

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    print(f"Conectado ao servidor em {HOST}:{PORT}")
    sender = threading.Thread(target=send, args=(s,))
    receiver = threading.Thread(target=receive, args=(s,))
    sender.start()
    receiver.start()
    receiver.join()
    sender.join()

    