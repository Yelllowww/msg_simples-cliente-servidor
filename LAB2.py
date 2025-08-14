import socket
#CLIENTE

HOST = 'xxxxxxxx'  
PORT = 65433        

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    print(f"Conectado ao servidor em {HOST}:{PORT}")

    mensagem ="""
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
    s.sendall(mensagem.encode())
    print(f"Mensagem enviada: {mensagem}")

    data = s.recv(1024)
    print(f"Mensagem recebida do servidor: {data.decode()}")