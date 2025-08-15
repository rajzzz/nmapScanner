#!/usr/bin/python3

import nmap 

scanner = nmap.PortScanner()

print("Welcome, this is a simple nmap automation tool")
print("<---------------------------------------------->")

ip_addr = input("Enter the IP address you want to scan: ")
type(ip_addr)

resp = input("""\nPlease enter the type of scan you want to print
                 1)SYN ACK scan
                 2)UDP Scan
                 3)Comprehensive Scan""")

if resp == '1':
    print("Nmap Version: ", scanner.nmap_version())
    scanner.scan(ip_addr, '1-1024', '-v -sS')
    print(scanner.scaninfo()}

if resp == '2':
    print("Nmap Version: ", scanner.nmap_version())

