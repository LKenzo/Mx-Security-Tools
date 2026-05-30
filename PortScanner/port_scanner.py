import os
import socket
import argparse
import sys
import concurrent.futures
from datetime import datetime
import time

def check_port(ip, port):
    st = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    st.settimeout(0.5)
    connection = st.connect_ex((ip, port))
    if connection == 0:
        print(f"Port {port} is OPEN")
    

parser = argparse.ArgumentParser()
parser.add_argument("-t", "--target", help="Set the ip of the target", required=True)
parser.add_argument("-p", "--port", help="set the target port", required=False)
parser.add_argument("-r", "--range", help="Set the range target ports ex: -r [p1]-[p2]", required=False) # I want to make 2 options, one is just scanning one port and one is multiple ports

args = parser.parse_args()

target_ip = args.target
port_list = []

if args.port:
    port_list.append(int(args.port))
elif args.range:
    parts = args.range.split('-')
    for p in range(int(parts[0]), int(parts[1]) + 1):
        port_list.append(p)
else:
    print("Error: You must provide either a -p or -r argument, [-h] for help")
    sys.exit(1)

#Running the scan
try:
    print("-" * 50)
    print(f"Scanning target {target_ip}")
    print(f"Time Started: {str(datetime.now())}")
    print("-" * 50)

    t1 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        for current_port in port_list:
            executor.submit(check_port, target_ip, current_port)

    t2 = time.time()

    total_time = t2 - t1
    print("-" * 50)
    print(f"Scan completed in: {total_time:.2f}seconds")
    sys.exit(0)
except KeyboardInterrupt:
    print("Error: Scan canceled. Exiting..")
    os._exit(1)
except socket.gaierror:
    print("Error: Ip could not be resolved. Exiting..")
    sys.exit(1)
except Exception as e:
    print(f"Unexpected error occured: {e}")