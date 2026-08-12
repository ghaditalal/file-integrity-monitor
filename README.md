# File Integrity Monitor

A simple Python-based File Integrity Monitoring (FIM) tool that uses **SHA-256 hashing** to detect changes in monitored files.

## Features

* Create a baseline using SHA-256 hashes
* Detect modified files
* Detect deleted files
* Detect newly created files
* Log security-related events
* Handle common errors such as missing or invalid baseline files
* Command-line interface using `argparse`

## How It Works

The tool creates a baseline containing the SHA-256 hash of each monitored file.

During an integrity check, the current hash of each file is compared with the stored baseline hash.

If the hashes are different, the file is considered **modified**.

The tool can also detect files that have been **deleted** or **newly added**.

## Usage

### Create a Baseline

```bash
python3 fim.py --baseline
```

### Check File Integrity

```bash
python3 fim.py --check
```

### Show Help

```bash
python3 fim.py --help
```

## Example

```text
[OK] UNCHANGED: monitored_files/notes.txt
[!] MODIFIED: monitored_files/test.txt
[!] DELETED: monitored_files/old.txt
[!] NEW: monitored_files/new.txt
```

## Logging

Security-related events are recorded in `fim.log`.

Example:

```text
2026-08-12 07:07:05 - WARNING - File modified: monitored_files/test.txt
```

## Error Handling

The tool handles common errors gracefully, including:

* Missing baseline file
* Invalid JSON in the baseline file

Example:

```text
[ERROR] Baseline file not found.
Create a baseline using --baseline.
```

## Technologies

* Python
* SHA-256
* `hashlib`
* `json`
* `argparse`
* `logging`
* `pathlib`

## What I Learned

This project helped me practice:

* Cryptographic hashing and SHA-256
* File Integrity Monitoring concepts
* Baseline creation and comparison
* Python error handling
* Security event logging
* Command-line arguments
* Linux file and directory operations

## Project Structure

```text
file-integrity-monitor/
├── fim.py
├── monitored_files/
├── .gitignore
└── README.md
```

## Disclaimer

This project was created for educational purposes as an introduction to cybersecurity concepts and Python-based security tooling.
