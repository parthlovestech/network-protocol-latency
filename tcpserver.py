"""
CS331 Project 5 - TCP Server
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
    parser.add_argument("--port", type=int, default=15002)
    args = parser.parse_args()

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server_socket.bind(("0.0.0.0", args.port))
    server_socket.listen(10)

    print(f"TCP server listening on port {args.port}")

    try:
        while True:
            connection, client_address = server_socket.accept()

            with connection:
                connection.settimeout(5)

                try:
                    data = receive_exact(connection, len(REQUEST))

                    if data == REQUEST:
                        connection.sendall(RESPONSE)

                except (socket.timeout, ConnectionError):
                    continue

    except KeyboardInterrupt:
        print("\nTCP server stopped.")

    finally:
        server_socket.close()


if __name__ == "__main__":
    main()