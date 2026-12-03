import csv
import statistics
from pathlib import Path

REQUEST = b"GET"
RESPONSE = b"Hello from the CS331 server!!!"
NUM_TRANSACTIONS = 50

BASE_DIR = Path(__file__).resolve().parent


def print_results(protocol, rtts):
    print("\n" + "=" * 45)
    print(f"{protocol.upper()} RTT Statistics")
    print("=" * 45)

    print(f"Transactions: {len(rtts)}")
    print(f"Mean RTT:     {statistics.mean(rtts):.6f} ms")
    print(f"Min RTT:      {min(rtts):.6f} ms")
    print(f"Max RTT:      {max(rtts):.6f} ms")
    print(f"Stddev RTT:   {statistics.stdev(rtts):.6f} ms")

    print("=" * 45)


def save_results(protocol, rtts):
    directory = BASE_DIR / "results"
    directory.mkdir(exist_ok=True)

    filename = directory / f"{protocol.lower()}_results.csv"

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Transaction", "RTT_ms"])

        for i, rtt in enumerate(rtts, start=1):
            writer.writerow([i, f"{rtt:.9f}"])

    print(f"Results saved to {filename}")