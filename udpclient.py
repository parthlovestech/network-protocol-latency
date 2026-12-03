"""
CS331 Project 5 - UDP Client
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("host")
    parser.add_argument("--port", type=int, default=15001)
    args = parser.parse_args()

    server_ip = socket.gethostbyname(args.host)
    server_address = (server_ip, args.port)

    rtts = []

    print(f"UDP server: {server_address}")
    print(f"Running {NUM_TRANSACTIONS} transactions...\n")

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.settimeout(5)

        for i in range(NUM_TRANSACTIONS):
            start = time.perf_counter_ns()

            client.sendto(REQUEST, server_address)
            data, address = client.recvfrom(1024)

            end = time.perf_counter_ns()

            if data != RESPONSE or address != server_address:
                raise ValueError("Unexpected server response")

            rtt = (end - start) / 1_000_000
            rtts.append(rtt)

            print(f"Transaction {i + 1:02d}: {rtt:.6f} ms")

    print_results("UDP", rtts)
    save_results("UDP", rtts)


if __name__ == "__main__":
    main()