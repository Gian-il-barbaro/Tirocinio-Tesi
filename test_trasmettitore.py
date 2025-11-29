#!/usr/bin/python3

import socket
import time

DP = 250    # numero di byte per pacchetto
EP = 10   # numero totale di pacchetti
DEST_IP = "127.0.0.1"   # IP del ricevitore (cambia con quello reale)
DEST_PORT = 5005        # Porta del ricevitore

if __name__ == "__main__":
    # Crea socket UDP
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Costruisce pacchetto di 250 byte "U"
    message = b'U' * DP

    c = 0
    while True:
        print(message)
        sock.sendto(message, (DEST_IP, DEST_PORT))  # invio pacchetto
        time.sleep(0.16)  # delay simile all'originale
        c += 1
        print(c)
        if c >= EP:  # dopo 1000 pacchetti, esce
            break

    sock.close()
    print("Trasmissione completata.")
