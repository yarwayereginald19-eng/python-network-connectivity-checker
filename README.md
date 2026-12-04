# Python Network Connectivity Checker

## About
This project is a simple Python command-line tool designed to check network connectivity and DNS resolution.

## Features
- Checks DNS hostname resolution.
- Tests network reachability using ping.
- Supports custom ping timeouts.
- Provides clear success and error messages.
- Includes automated unit tests.

## Technologies
- Python
- Socket
- Subprocess
- Unittest

## Installation
1. Download or clone this repository.
2. Make sure Python 3.9 or newer is installed.
3. Open the project folder in your terminal.

## Usage

```bash
python main.py example.com
```

To set a custom timeout:

```bash
python main.py example.com --timeout 5
```

## Run Tests

```bash
python -m unittest -v
```

## Purpose
This project demonstrates basic Python programming, network troubleshooting, error handling, and software testing.

## License
MIT License.
