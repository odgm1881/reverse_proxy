import asyncio
import socket

from typing import Tuple

REVERSE_ADDRESS = ("127.0.0.1", 8000)
SERVER_ADDRESS = ("127.0.0.1", 8080)

class ReverseProxy:
    def __init__(
        self,
        loop: asyncio.AbstractEventLoop,
        reverse_address: Tuple[str, int],
        server_address: Tuple[str, int],
    ):
        self.loop = loop
        self.tasks_clients = []

        self.reverse_address = reverse_address
        self.server_address = server_address

        self.client_id_counter = 0

    async def run(self):
        await self.create_reverse_serv()

    async def create_reverse_serv(self):
        try:
            reverse_front_serv = socket.socket()

            reverse_front_serv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            reverse_front_serv.setblocking(False)

            reverse_front_serv.bind(self.reverse_address)
            reverse_front_serv.listen()

            print(f"Reverse Proxy listening on {self.reverse_address}")
            print(f"Forwarding to {self.server_address}\n")

            while True:
                reverse_front_client, addr = await self.loop.sock_accept(
                    reverse_front_serv
                )
                reverse_front_client.setblocking(False)

                client_id = self.client_id_counter
                self.client_id_counter += 1

                print(f"[Client #{client_id}] Connected from {addr}")

                self.tasks_clients.append(
                    asyncio.create_task(self.handler_client(reverse_front_client, client_id, addr))
                )
        except (ConnectionError, OSError) as e:
            print(f"Error creating reverse server: {e}")
        except Exception as e:
            print(f"Unexpected error in reverse server: {e}")

    async def create_server_connection(self, client_id: int) -> socket.socket:
        try:
            server_socket = socket.socket()
            server_socket.setblocking(False)
            await self.loop.sock_connect(server_socket, self.server_address)
            print(f"[Client #{client_id}] Created dedicated connection to server")
            return server_socket
        except (ConnectionError, OSError) as e:
            print(f"[Client #{client_id}] Connection/OS error: {e}")
            raise
        except Exception as e:
            print(f"[Client #{client_id}] Unexpected error: {e}")
            raise

    async def handler_client(self, client: socket.socket, client_id: int, addr: Tuple[str, int]):
        server_socket = None
        request_id = 0

        try:
            server_socket = await self.create_server_connection(client_id)

            while True:
                request = await self.loop.sock_recv(client, 1024)

                if not request:
                    print(f"[Client #{client_id}] Disconnected gracefully")
                    break

                print(f"[Client #{client_id}][Request #{request_id}] Received {len(request)} bytes")

                await self.loop.sock_sendall(server_socket, request)

                response = await self.loop.sock_recv(server_socket, 1024)

                if not response:
                    print(f"[Client #{client_id}] Server closed connection")
                    break

                await self.loop.sock_sendall(client, response)
                print(f"[Client #{client_id}][Request #{request_id}] Sent {len(response)} bytes back\n")

                request_id += 1

        except (ConnectionError, OSError) as e:
            print(f"[Client #{client_id}] Connection/OS error: {e}")
        except Exception as e:
            print(f"[Client #{client_id}] Unexpected error: {e}")
        finally:
            print(f"[Client #{client_id}] Cleaning up connections")
            client.close()
            if server_socket:
                server_socket.close()


async def main():
    loop = asyncio.get_running_loop()

    reverse_proxy = ReverseProxy(
        loop=loop, reverse_address=REVERSE_ADDRESS, server_address=SERVER_ADDRESS
    )

    await reverse_proxy.run()


asyncio.run(main())
