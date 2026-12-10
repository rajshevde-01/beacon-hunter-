# BeaconHunter

BeaconHunter is a lightweight forensic tool for SOC analysts to detect Command and Control (C2) beaconing in network traffic logs (Firewall, Proxy, or Zeek/Bro).

## How it Works
It groups connections by Source IP, Destination IP, and Destination Port. For each group, it calculates the time delta between consecutive requests. A low **Standard Deviation** in these deltas indicates a highly regular, automated heartbeat.

## Usage
1. Prepare a CSV with headers: `timestamp,src_ip,dst_ip,dst_port` (Timestamp should be ISO8601 or Epoch).
2. Run the script:
   ```bash
   python beacon_hunter.py --file network_logs.csv --threshold 5.0 --min-hits 10
   ```

## Interpretation
- **Interval**: Average time between connections.
- **StdDev**: How much the timing varies. A StdDev close to 0 suggests a machine-gun or fixed-interval heartbeat.
- **Score**: A weighted calculation of regularity and frequency.