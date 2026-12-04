# Network Connectivity Checker

A small, beginner-friendly command-line tool that checks whether a hostname resolves through DNS and whether it responds to a single ping. It uses only the Python standard library.

## Requirements

- Python 3.9 or newer
- The operating system's `ping` command available on `PATH`

## Run it

From this directory:

```bash
python main.py example.com
```

Set a custom ping timeout (in seconds):

```bash
python main.py example.com --timeout 5
```

The program prints separate DNS and ping results. It exits with status `0` when both checks pass, `1` when a check fails, and `2` for invalid host input. A failed ping does not necessarily mean DNS is broken: some networks block ICMP traffic.

## Run the tests

```bash
python -m unittest -v
```

The tests mock DNS and ping calls, so they do not need an internet connection.

## What this project demonstrates

- DNS hostname resolution with `socket`
- Safe subprocess execution without `shell=True`
- Cross-platform ping command selection
- Timeouts and clear error handling
- Automated tests with `unittest` and mocks

## Contribution note

This is an added example project prepared as a local modification of the upstream beginner-project collection. It has not been submitted to or accepted by the upstream maintainers.
