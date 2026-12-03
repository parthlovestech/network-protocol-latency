"""
CS331 Project 5 - HTTP Client
Author: Parth Thapa Chhetri
"""

import http.client
import socket
import time
import argparse

from utils import (
    RESPONSE,
    NUM_TRANSACTIONS,
    print_results,
    save_results
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("host")
    parser.add_argument("--port", type=int, default=15003)
    args = parser.parse_args()

    server_ip = socket.gethostbyname(args.host)

    rtts = []

    print(f"HTTP server: {server_ip}:{args.port}")
    print(f"Running {NUM_TRANSACTIONS} transactions...\n")

    for i in range(NUM_TRANSACTIONS):

        connection = http.client.HTTPConnection(
            server_ip,
            args.port,
            timeout=5
        )

        try:
            start = time.perf_counter_ns()

            connection.request(
                "GET",
                "/",
                headers={"Connection": "close"}
            )

            response = connection.getresponse()
            data = response.read()

            end = time.perf_counter_ns()

            if response.status != 200 or data != RESPONSE:
                raise ValueError("Unexpected server response")

        finally:
            connection.close()

        rtt = (end - start) / 1_000_000
        rtts.append(rtt)

        print(f"Transaction {i + 1:02d}: {rtt:.6f} ms")

    print_results("HTTP", rtts)
    save_results("HTTP", rtts)


if __name__ == "__main__":
    main()