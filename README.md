# Python Multithreaded Port Scanner

A fast, lightweight, and simple command-line port scanner using Python.

This tool takes a target IP address and scans a specified range of port to identify open services. 

## Features
- **MultiThreading:** To scan dozens of ports simultaneously.
- **Command Line Interface:** Uses `argparse` for easy terminal usage.

## Guide
Make sure Python is installed in your device. Use this command in your terminal:
`python --version`

It should give an output of the python version that you own, if not please install python in your device.

After making sure python is installed. Proceed with these steps:

1. Clone this repository to your computer.
2. Open your terminal and run the script with a target ip address(`-t`) and choosing either (`-p`) or (`-r`) for scanning options.

Example:
`python port_scanner.py -t [ip_target] -r [ip_range1]-[ip_range2]`
[!NOTE]
Use -h or --help to get more information

## Testing The Scanner
This repository includes a `port_testing.py` file which acts as a mock server. Intended to test the port scanner
1. Open a terminal and run `python port_testing.py` to start the server.
2. Open a second terminal and use the scanner to scan your localhost (`127.0.0.1`) and (`-p 1234`)to find the open port!