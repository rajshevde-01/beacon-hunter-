#!/usr/bin/env python3
import csv
import argparse
import math
from datetime import datetime
from collections import defaultdict

def calculate_stats(deltas):
    if len(deltas) < 2:
        return 0, 0
    mean = sum(deltas) / len(deltas)
    variance = sum((x - mean) ** 2 for x in deltas) / len(deltas)
    std_dev = math.sqrt(variance)
    return mean, std_dev

def main():
    parser = argparse.ArgumentParser(description='Analyze logs for periodic beaconing.')
    parser.add_argument('--file', required=True, help='Path to CSV log file')
    parser.add_argument('--threshold', type=float, default=10.0, help='Max StdDev to flag (lower is more periodic)')
    parser.add_argument('--min-hits', type=int, default=5, help='Minimum connections to consider')
    args = parser.parse_args()

    flows = defaultdict(list)

    try:
        with open(args.file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                key = (row['src_ip'], row['dst_ip'], row['dst_port'])
                try:
                    ts = float(row['timestamp'])
                except ValueError:
                    ts = datetime.fromisoformat(row['timestamp']).timestamp()
                flows[key].append(ts)
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    print(f"{'SOURCE':<15} {'DESTINATION':<15} {'PORT':<6} {'HITS':<6} {'INTERVAL':<10} {'STD_DEV':<10}")
    print("-" * 70)

    for flow, timestamps in flows.items():
        if len(timestamps) < args.min_hits:
            continue
        
        timestamps.sort()
        deltas = [timestamps[i+1] - timestamps[i] for i in range(len(timestamps)-1)]
        mean, std_dev = calculate_stats(deltas)

        if std_dev <= args.threshold:
            src, dst, port = flow
            print(f"{src:<15} {dst:<15} {port:<6} {len(timestamps):<6} {round(mean, 2):<10} {round(std_dev, 2):<10} [!] POTENTIAL BEACON")

if __name__ == '__main__':
    main()