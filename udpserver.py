"""
CS331 Project 5 - UDP Server
Author: Parth Thapa Chhetri
"""

import socket
import argparse

from utils import REQUEST, RESPONSE


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=15001)
    args = parser.parse_args()

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_DGRAM
    )

    server_socket.bind(("0.0.0.0", args.port))

    print(f"UDP server listening on port {args.port}")

    try:
        while True:
            data, client_address = server_socket.recvfrom(1024)

            if data == REQUEST:
                server_socket.sendto(RESPONSE, client_address)

    except KeyboardInterrupt:
        print("\nUDP server stopped.")

    finally:
        server_socket.close()


if __name__ == "__main__":
    main()