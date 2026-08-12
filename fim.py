import hashlib
import json
import argparse
import logging
from pathlib import Path


logging.basicConfig(
    filename="fim.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def calculate_hash(file_path):
    with open(file_path, "rb") as file:
        return hashlib.sha256(file.read()).hexdigest()


def create_baseline():
    monitor_dir = Path("monitored_files")
    baseline = {}

    for file_path in monitor_dir.iterdir():
        if file_path.is_file():
            file_hash = calculate_hash(file_path)
            baseline[str(file_path)] = file_hash

    with open("baseline.json", "w") as file:
        json.dump(baseline, file, indent=4)


def check_integrity():
    try:
        with open("baseline.json", "r") as file:
            baseline = json.load(file)

    except FileNotFoundError:
        print("[ERROR] Baseline file not found.")
        print("Create a baseline using --baseline.")
        return

    except json.JSONDecodeError:
        print("[ERROR] Baseline file contains invalid JSON.")
        print("Create a new baseline using --baseline.")
        return

    baseline_files = set(baseline.keys())

    monitor_dir = Path("monitored_files")
    current_files = set()

    for file_path in monitor_dir.iterdir():
        if file_path.is_file():
            current_files.add(str(file_path))

            if str(file_path) in baseline:
                baseline_hash = baseline[str(file_path)]
                current_hash = calculate_hash(file_path)

                if baseline_hash != current_hash:
                    print("[!] MODIFIED:", file_path)
                    logging.warning("File modified: %s", file_path)
                else:
                    print("[OK] UNCHANGED:", file_path)
                    logging.info("File unchanged: %s", file_path)

    deleted_files = baseline_files - current_files

    for file_path in deleted_files:
        print("[!] DELETED:", file_path)
        logging.warning("File deleted: %s", file_path)

    new_files = current_files - baseline_files

    for file_path in new_files:
        print("[!] NEW:", file_path)
        logging.warning("New file detected: %s", file_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="A simple File Integrity Monitoring tool."
    )

    command_group = parser.add_mutually_exclusive_group()

    command_group.add_argument(
        "--baseline",
        action="store_true",
        help="Create a new baseline."
    )

    command_group.add_argument(
        "--check",
        action="store_true",
        help="Check file integrity."
    )

    args = parser.parse_args()

    if args.baseline:
        create_baseline()

    if args.check:
        check_integrity()