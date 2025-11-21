# Importa o módulo socket
from socket import *
import sys # Necessário para encerrar o programa

# Cria o socket TCP (orientado à conexão)
serverSocket = socket(AF_INET, SOCK_STREAM)

# Prepara o socket do servidor
serverPort = 8080  # Defina uma porta que não seja 80
serverSocket.bind(('', serverPort))  # O servidor escuta em todas as interfaces na porta definida

serverSocket.listen(1)  # O servidor pode aceitar até 1 conexão

while True:
    # Estabelece a conexão
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()  # Aceita a conexão do cliente

    try:
        # Recebe a mensagem do cliente (requisição HTTP)
        message = connectionSocket.recv(1024).decode()  # Recebe a requisição
        filename = message.split()[1]  # Extrai o nome do arquivo solicitado
        f = open(filename[1:])  # Abre o arquivo solicitado
        outputdata = f.read()  # Lê o conteúdo do arquivo

        # Envia a linha de status do cabeçalho HTTP
        connectionSocket.send("HTTP/1.1 200 OK\r\n".encode())  # Envia status 200 OK
        connectionSocket.send("Content-Type: text/html\r\n".encode())  # Define o tipo de conteúdo
        connectionSocket.send("\r\n".encode())  # Finaliza o cabeçalho

        # Envia o conteúdo do arquivo ao cliente
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())  # Envia uma quebra de linha após o conteúdo

        # Fecha a conexão com o cliente
        connectionSocket.close()
    except IOError:
        # Envia mensagem de erro 404 se o arquivo não for encontrado
        connectionSocket.send("HTTP/1.1 404 Not Found\r\n".encode())  # Envia status 404 Not Found
        connectionSocket.send("\r\n".encode())  # Finaliza o cabeçalho

        # Fecha a conexão com o cliente
        connectionSocket.close()
# Fecha o socket do cliente
serverSocket.close()
sys.exit()  # Encerra o programa