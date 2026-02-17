import socket


REVERSE_PROXY_ADDRESS = ("127.0.0.1", 8000)


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect(REVERSE_PROXY_ADDRESS)
        print(f"Connected to reverse proxy at {REVERSE_PROXY_ADDRESS}")
        print("Type your messages (type 'quit' to exit):\n")

        while True:
            message = input(">> ")

            if message.lower() in ['quit', 'exit', 'q']:
                print("Closing connection...")
                break

            client_socket.sendall(message.encode('utf-8'))

            response = client_socket.recv(1024)
            print(f"<< {response.decode('utf-8')}\n")

    except ConnectionRefusedError:
        print("Could not connect to reverse proxy. Is it running?")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()


if __name__ == "__main__":
    main()
