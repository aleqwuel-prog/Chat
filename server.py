import socket
import threading


HOST = '127.0.0.1'
PORT = 55555


USERS = {
    "admin": "1234",
    "user1": "p@ss",
    "guest": "guest"
}

clients = []


def broadcast(message, _client):

    for client in clients:
        if client != _client:
            try:
                client.send(message)
            except:
                clients.remove(client)


def handle_client(client):

    try:

        client.send("AUTH_REQ".encode('utf-8'))
        auth_data = client.recv(1024).decode('utf-8').split(':')

        if len(auth_data) == 2 and USERS.get(auth_data[0]) == auth_data[1]:
            username = auth_data[0]
            client.send("AUTH_SUCCESS".encode('utf-8'))
            clients.append(client)
            print(f"Користувач {username} підключився.")
            broadcast(f"--- {username} приєднався до чату ---".encode('utf-8'), client)
        else:
            client.send("AUTH_FAILED".encode('utf-8'))
            client.close()
            return


        while True:
            message = client.recv(1024)
            if not message:
                break
            broadcast(f"{username}: {message.decode('utf-8')}".encode('utf-8'), client)
    except:
        pass
    finally:
        if client in clients:
            clients.remove(client)
        client.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Сервер запущено на {HOST}:{PORT}")

    while True:
        client, address = server.accept()
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()


if __name__ == "__main__":
    start_server()