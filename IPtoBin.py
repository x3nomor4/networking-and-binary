#!/bin/python3

# IP/networking material inspired by CompTIA A+ 2026 -- Daniel H.

""" 
Comparison between two IPv4 addresses using the original IP's
subnet mask values to formulate a raw binary visualization
and determination of whether the two IPs are on the same network or not
"""

# ui to gather info
IP1 = ""
while IP1 == "":

    IP1 = input("Enter the first IPv4 address: ")

    if IP1 != "":
        break

SUBNET = ""
while SUBNET == "":

    SUBNET = input("Enter the Subnet Mask for IP 1: ")

    if SUBNET != "":
        break

IP2 = ""
while IP2 == "":
    IP2 = input("Enter the second IPv4 address: ")

    if IP2 != "":
        break


# determine the binary output of each octet
# 128 64 32 16 8 4 2 1


def IPtoBin(ip):
    bits = ip.split(".")
    bit_oct = []
    for i in bits:
        binary = format(int(i), '08b')
        bit_oct.append(binary)

    form_ip = ".".join(bit_oct)
    print("\nBinary: ", form_ip)


def networkAddress(ip, subnet):
    ip_octets = ip.split(".")
    subnet_octets = subnet.split(".")

    network_octets = []

    for i in range(4):
        network = int(ip_octets[i]) & int(subnet_octets[i])
        network_octets.append(str(network))

    return ".".join(network_octets)


def sameSubnet(ip1, ip2, subnet):
    network1 = networkAddress(ip1, subnet)
    network2 = networkAddress(ip2, subnet)

    print("\nIP 1 Network Address:", network1)
    print("IP 2 Network Address:", network2)

    if network1 == network2:
        print("\nBoth IP addresses are on the SAME subnet.")
        return True
    else:
        print("\nThe IP addresses are on DIFFERENT subnets.")
        return False


if __name__ == "__main__":
    IPtoBin(IP1)
    IPtoBin(SUBNET)
    IPtoBin(IP2)

    sameSubnet(IP1, IP2, SUBNET)

