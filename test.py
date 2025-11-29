file = open("dump.txt", "r")
data = ""
currentline = 0
count = 1
expectetd_length = 250
firstpayload = True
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
                print(f"number: {count} data packet {data}")
                count += 1
            currentline = 0
            data = ""
    #ultimo pacchetto
    if data != "":
        print(f"number: {count} data packet {data}")  # Stampa l'ultimo pacchetto
        count += 1