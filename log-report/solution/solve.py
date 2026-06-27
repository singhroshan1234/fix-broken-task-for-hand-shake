#!/usr/bin/env python3

import json
import re
from collections import Counter


LOG_FILE = "/app/access.log"
OUTPUT_FILE = "/app/report.json"


def parse_log():
    total_requests = 0
    unique_ips = set()
    path_counter = Counter()

    with open(LOG_FILE, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            total_requests += 1

            # Extract client IP
            ip = line.split()[0]
            unique_ips.add(ip)

            # Extract requested path
            match = re.search(
                r'"(?:GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS)\s+([^\s]+)',
                line,
            )

            if match:
                path_counter[match.group(1)] += 1

    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": path_counter.most_common(1)[0][0] if path_counter else None,
    }


def main():
    report = parse_log()

    with open(OUTPUT_FILE, "w") as outfile:
        json.dump(report, outfile, indent=2)

    print(f"Report written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()