"""
CS331 Project 5 - Extension 1
Persistent TCP Server
Author: Parth Thapa Chhetri
"""

import socket
import argparse

from utils import REQUEST, RESPONSE


def receive_exact(connection, size):
    data = b""

    while len(data) < size:
        chunk = connection.recv(size - len(data))

        if not chunk:
            break

        data += chunk

    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=15005)
    args = parser.parse_args()

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server.bind(("0.0.0.0", args.port))
    server.listen(10)

    print(f"Persistent TCP server listening on port {args.port}")

    try:
        while True:
            connection, address = server.accept()

            print(f"Client connected: {address}")

            count = 0

            with connection:
                connection.settimeout(5)

                try:
                    while True:
                        data = receive_exact(
                            connection, len(REQUEST)
                        )

                        if not data:
                            break

                        if data != REQUEST:
                            break

                        connection.sendall(RESPONSE)
                        count += 1

                except (socket.timeout, ConnectionError):
                    pass

            print(f"Client disconnected: {address}")
            print(f"Transactions completed: {count}")

    except KeyboardInterrupt:
        print("\nPersistent TCP server stopped.")

    finally:
        server.close()


if __name__ == "__main__":
    main()