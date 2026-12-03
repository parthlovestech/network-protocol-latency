"""
CS331 Project 5 - TCP Client
Author: Parth Thapa Chhetri
"""

import socket
import time
import argparse

from utils import (
    REQUEST,
    RESPONSE,
    NUM_TRANSACTIONS,
    print_results,
    save_results
)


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
    parser.add_argument("host")
    parser.add_argument("--port", type=int, default=15002)
    args = parser.parse_args()

    server_ip = socket.gethostbyname(args.host)
    server_address = (server_ip, args.port)

    rtts = []

    print(f"TCP server: {server_address}")
    print(f"Running {NUM_TRANSACTIONS} transactions...\n")

    for i in range(NUM_TRANSACTIONS):

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(5)

            start = time.perf_counter_ns()

            client.connect(server_address)
            client.sendall(REQUEST)

            data = receive_exact(client, len(RESPONSE))

            end = time.perf_counter_ns()

            if data != RESPONSE:
                raise ValueError("Unexpected server response")

        rtt = (end - start) / 1_000_000
        rtts.append(rtt)

        print(f"Transaction {i + 1:02d}: {rtt:.6f} ms")

    print_results("TCP", rtts)
    save_results("TCP", rtts)


if __name__ == "__main__":
    main()