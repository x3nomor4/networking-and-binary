#!/bin/python3
import socket
import re
import time

# planning to add MAC storage and referencing possibly through JSON
# want to add MAC naming -- i.e. "Kitchen" being called thus using a specific
# MAC that can be pulled
'''
Simple MAC validation and IP broadcast address tool that
will send a UDP packet to port 9 to initiate startup using
Wake-On-Lan (WOL) enabled in a user's BIOS/UEFI settings.
Function relies on the user's subnet mask being assumed as
"255.255.255.0", please be aware.
'''

MAC = input("Enter Target MAC address: ")

MAC = MAC.replace(":", "").replace("-", "")

MAC = MAC.upper()

IP = input("Enter IP destination: ")

# taking the last octet assuming the subnet mask is 255.255.255.0
# replacing the last octet with .255 to formulate the broadcast IP

broadcastIP = IP.rsplit(".", 1)[0] + ".255"


def validateMAC(mac):
	# verifying a match of 12 hexadecimal characters 0-9, A-F, a-f
	if re.fullmatch(r"[0-9A-Fa-f]{12}", mac):
		# print("Valid MAC.")
		return True
	else:
		# print("Invalid MAC.")
		return False


def formulateBits(bits):
	if validateMAC(bits) == True:
		print("Valid MAC.")
		mac1 = bits.split(":")
		mac_bits = []
		for i in mac1:
			mac_bits.append(i)
		# print(mac_bits)

		for i in mac_bits:
			for_mac = ''.join(mac_bits)
		# print(f'mac: {for_mac}')
	else:
		print("Invalid MAC.")
		# print("Please try again.")
		pass


def magicSpell(curse):
	if validateMAC(curse) == True:
		print("Created.")

		b_portion = b"\xFF" * 6
		m_portion = bytes.fromhex(MAC)

		m_bytes = (m_portion * 16)

		payload = b_portion + m_bytes

		# print(payload)
		return payload

	else:
		# print("Validation error!")
		pass


def sendMagic(ip, payload):
	# make the socket using built-in
	sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

	# enable broadcast
	sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

	# kinda arbitrary, used the docs though, managed to work on Linux systems

	try:
		# Send packet to UDP port 9
		print(f"Attempting send to {ip} using port 9/UDP...")
		if payload != None:
			for i in range(10):
				sock.sendto(payload, (ip, 9))
				time.sleep(0.01)
				# print(f"<payload>{i}", end="|")
			time.sleep(1.5)
			print("Success!")
		else:
			time.sleep(1.5)
			print("Error sending packet. Invalid argument/payload.")

		# for loop because it doesn't always work first-shot

	except OSError:
		print(f"Error sending to {ip}")


formulateBits(MAC)

magic_packet = magicSpell(MAC)

sendMagic(broadcastIP, magic_packet)
