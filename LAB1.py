import socket
#SERVIDOR

HOST = 'xxxxxxxx'  
PORT = 65432        
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor escutando em {HOST}:{PORT}")

    conn, addr = s.accept()
    with conn:
        print(f"Conectado a: {addr}")

        data = conn.recv(1024)
        print(f"Mensagem recebida do cliente: {data.decode()}")

        resposta = """
           o
           |
         ,'~'.
        /     
       |   ____|_
       |  '___,,_'         .----------------.
       |  ||(o |o)|       ( KILL ALL HUMANS! )
       |   -------         ,----------------'
       |  _____|         -'
       \  '####,
        -------
      /________
    (  )        |)
    '_ ' ,------|\         _
   /_ /  |      |_\        ||
  /_ /|  |     o| _\      _|| 
 /_ / |  |      |\ _\____//' |
(  (  |  |      | (_,_,_,____/
 \ _\ |   ------|        
  \ _\|_________|
   \ _\ \__\\__
   |__| |__||__|
||/__/  |__||__|
        |__||__|
        |__||__|
        /__)/__)
       /__//__/
      /__//__/
     /__//__/.
   .'    '.   '.
  (_kOs____)____)    
"""
        conn.sendall(resposta.encode())
        print("Resposta enviada ao cliente.")