from operator import xor
import time
 
message = b''
LB = 0		#bit persi
RP = 0 		#pacchetti ricevuti
CB = 0		#bit corrotti
CP = 0		#pacchetti corrotti
DP = 250	#numero di byte del pacchetto
EP = 1000	#numero di pacchetti attesi
BIT_DISTRIBUTION = [0 for i in range(17)]
PACKAGE_DISTRIBUTION = [0 for i in range(9)]
PACKAGE_SEQUENCE = 0
CORRUPTION_DISTRIBUTION = 0

def byte_xor(s1,s2):
	global LB
	global BIT_DISTRIBUTION
	xor = ''
	i = 0
	sequence_length = 0
	for c1 in s1:
		try:
			xor += bin(c1 ^ s2[i])[2:]
			i+=1
		except Exception:
			LB += 2000 - i
			res = xor.count('1')
			return res
			
	for c1 in xor:
		if(c1 == '1'):
			sequence_length += 1
		elif(sequence_length > 16):
			BIT_DISTRIBUTION[16] += 1
			sequence_length = 0
		elif(sequence_length > 0):
			BIT_DISTRIBUTION[sequence_length - 1] +=  1
			sequence_length = 0
						
	if(sequence_length > 16):
		BIT_DISTRIBUTION[16] += 1
		sequence_length = 0
	elif(sequence_length > 0):
		BIT_DISTRIBUTION[sequence_length - 1] +=  1
		sequence_length = 0
		
		
	res = xor.count('1')
	return res
	
def on_recv(payload):
	global message
	global RP
	global CB
	global CP
	global last_message
	global PACKAGE_DISTRIBUTION
	global PACKAGE_SEQUENCE
	global CORRUPTION_DISTRIBUTION
	
	sequence_length = 0
	last_message = time.time()
	RP += 1
	corrupted_bits = byte_xor(message,payload)
	CORRUPTION_DISTRIBUTION += corrupted_bits * 100
	if(corrupted_bits > 0):
		CP += 1
		PACKAGE_SEQUENCE += 1
	elif(PACKAGE_SEQUENCE > 8):
		PACKAGE_DISTRIBUTION[8] += 1
		PACKAGE_SEQUENCE = 0
	elif(PACKAGE_SEQUENCE > 0):
		PACKAGE_DISTRIBUTION[PACKAGE_SEQUENCE - 1] +=  1
		PACKAGE_SEQUENCE = 0
		
	CB += corrupted_bits
	print(payload)
	
if __name__ == "__main__":
	message = b'U' * DP
	c = 0
	file = open("dump.txt", "r")
	data = ""
	currentline = 0
	count = 1
	while(True):
		with file:
			for line in file:
				currentline += 1
				line = line.strip()
				if line.startswith("0x"):
					if currentline == 2:
						data += line[62:]
					if currentline > 2:
						data += line[50:]
					
				else:
					if data != "" :
						#print(f"number: {count} data packet {data}")
						count += 1
						on_recv(data.encode()) #conversione in sequenza di byte
					currentline = 0
					data = ""
			#ultimo pacchetto
			if data != "":
				#print(f"number: {count} data packet {data}")  # Stampa l'ultimo pacchetto
				count += 1
				on_recv(data.encode()) #conversione in sequenza di byte
			if(count > EP):
				break	
	if(PACKAGE_SEQUENCE > 8):
		PACKAGE_DISTRIBUTION[8] += 1
		PACKAGE_SEQUENCE = 0
	elif(PACKAGE_SEQUENCE > 0):
		PACKAGE_DISTRIBUTION[PACKAGE_SEQUENCE - 1] += 1
		PACKAGE_SEQUENCE = 0
	
	print("numero di pacchetti persi: " + str(EP - RP))
	print("numero di pacchetti corrotti: " + str(CP))
	if(CP != 0):
		print("percentuale media di corruzione del pacchetto: " + str(CORRUPTION_DISTRIBUTION / (CP*2000)) + "%")
	print("numero di bit persi: " + str(LB))
	print("numero di bit corrotti: " + str(CB))
	for elem in BIT_DISTRIBUTION:
		print("#bit " + str(c) + ": " + str(elem))
		c+=1
	c = 1
	for elem in PACKAGE_DISTRIBUTION:
		print("#package " + str(c) + ": " + str(elem))
		c+=1
	