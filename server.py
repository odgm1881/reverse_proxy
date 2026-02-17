import asyncio


SERVER_ADDRESS = ("127.0.0.1", 8080)


async def handle_client(reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
    """Handle a single client connection - echo everything back"""
    addr = writer.get_extra_info("peername")
    print(f"Connected: {addr}")

    try:
        while True:
            data = await reader.read(1024)
            if not data:
                break

            message = data.decode("utf-8")
            print(f"Received: {message}")

            response = f"Echo: {message}"
            writer.write(response.encode("utf-8"))
            await writer.drain()

    except Exception as e:
        print(f"Error: {e}")
    finally:
        writer.close()
        await writer.wait_closed()
        print(f"Disconnected: {addr}\n")


async def main():
    server = await asyncio.start_server(
        handle_client, SERVER_ADDRESS[0], SERVER_ADDRESS[1]
    )

    print(f"Echo Server listening on {SERVER_ADDRESS}\n")

    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
