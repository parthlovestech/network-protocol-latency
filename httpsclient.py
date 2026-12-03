"""
CS331 Project 5 - HTTPS Client
Author: Parth Thapa Chhetri
"""

import http.client
import socket
import ssl
import time
import argparse
from pathlib import Path

from utils import (
    RESPONSE,
    NUM_TRANSACTIONS,
    print_results,
    save_results
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("host")
    parser.add_argument("--port", type=int, default=15004)
    args = parser.parse_args()

    certificate = (
        Path(__file__).resolve().parent
        / "certs"
        / "cert.pem"
    )

    context = ssl.create_default_context(
        cafile=str(certificate)
    )

    context.minimum_version = ssl.TLSVersion.TLSv1_2

    server_ip = socket.gethostbyname(args.host)

    rtts = []

    print(f"HTTPS server: {server_ip}:{args.port}")
    print(f"Running {NUM_TRANSACTIONS} transactions...\n")

    for i in range(NUM_TRANSACTIONS):

        connection = http.client.HTTPSConnection(
            args.host,
            args.port,
            timeout=5,
            context=context
        )

        # Use the previously resolved IPv4 address.
        # Preserve the hostname for certificate verification.
        connection._create_connection = (
            lambda address, timeout, source_address:
            socket.create_connection(
                (server_ip, address[1]),
                timeout,
                source_address
            )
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

    print_results("HTTPS", rtts)
    save_results("HTTPS", rtts)


if __name__ == "__main__":
    main()