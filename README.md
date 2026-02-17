# Async Reverse Proxy

A lightweight, high-performance asynchronous reverse proxy built with Python's `asyncio`.

## Overview

This project implements a reverse proxy that can handle multiple concurrent client connections efficiently using asynchronous I/O. Each client connection gets its own dedicated connection to the backend server, preventing data races and ensuring isolation between clients.

### Key Design Decisions

1. **One connection per client**: Each client gets a dedicated socket connection to the backend server
2. **Async I/O**: Uses `asyncio` with non-blocking sockets for concurrent handling
3. **No shared state**: Eliminates race conditions by avoiding shared socket connections

## Project Structure

```
reverse_proxy/
├── src/
│   └── proxy.py          # Main reverse proxy implementation
├── server.py             # Example async echo server (for testing)
├── client.py             # Example client (for testing)
└── README.md
```

## Files

- **`src/proxy.py`**: The reverse proxy implementation
- **`server.py`**: Example asynchronous echo server (demonstrates backend server)
- **`client.py`**: Example client for testing the proxy

**Note**: `server.py` and `client.py` are provided as examples for testing purposes. The proxy works with any TCP server.

## Requirements

- Python 3.7+
- No external dependencies (uses only standard library)

## Usage

### 1. Start the Backend Server

```bash
python server.py
```

The example server listens on `127.0.0.1:8080` and echoes back any received messages.

### 2. Start the Reverse Proxy

```bash
python src/proxy.py
```

The proxy listens on `127.0.0.1:8000` and forwards requests to `127.0.0.1:8080`.

### 3. Connect Clients

```bash
# Terminal 1
python client.py

# Terminal 2
python client.py

# Terminal 3
python client.py
```

Each client can send messages independently through the proxy to the backend server.

## Configuration

Edit the constants in the respective files:

**`src/proxy.py`:**
```python
REVERSE_ADDRESS = ("127.0.0.1", 8000)  # Proxy listening address
SERVER_ADDRESS = ("127.0.0.1", 8080)   # Backend server address
```

**`server.py`:**
```python
SERVER_ADDRESS = ("127.0.0.1", 8080)   # Server listening address
```

**`client.py`:**
```python
REVERSE_PROXY_ADDRESS = ("127.0.0.1", 8000)  # Proxy address to connect to
```

## Why Async Backend Servers?

**Important**: For the proxy to work efficiently with multiple concurrent connections, **the backend server must also be asynchronous**.

## License

MIT License - feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Built as a learning project for understanding async I/O patterns and reverse proxy architectures in Python.
