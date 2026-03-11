import socket
import threading


def receive_messages(client):

    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == "AUTH_REQ":
                continue
            print(f"\n{message}")
        except:
            print("З'єднання з сервером розірвано.")
            client.close()
            break


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1', 55555))

   
    login = input("Введіть логін: ")
    password = input("Введіть пароль: ")


    header = client.recv(1024).decode('utf-8')
    if header == "AUTH_REQ":
        client.send(f"{login}:{password}".encode('utf-8'))

    response = client.recv(1024).decode('utf-8')
    if response == "AUTH_SUCCESS":
        print("Вхід успішний! Ви можете писати повідомлення.")


        thread = threading.Thread(target=receive_messages, args=(client,))
        thread.start()


        while True:
            msg = input("")
            if msg.lower() == 'exit':
                client.close()
                break
            client.send(msg.encode('utf-8'))
    else:
        print("Помилка входу: невірний логін або пароль.")
        client.close()


if __name__ == "__main__":
    start_client()