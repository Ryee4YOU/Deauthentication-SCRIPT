============================================================
   SIMPLE PYTHON DEAUTHER TOOL (SCAPY VERSION)
   Created by: Ryee4YOU
============================================================

[!] DISCLAIMER / PERINGATAN KERAS [!]
Tool ini dibuat HANYA UNTUK TUJUAN EDUKASI dan TESTING jaringan milik sendiri.
Penulis tidak bertanggung jawab atas penyalahgunaan script ini untuk:
1. Menjahili Wi-Fi tetangga/sekolah/kafe.
2. Tindakan ilegal (DoS Attack) yang melanggar hukum.
DOSA DAN RESIKO DITANGGUNG SENDIRI.

------------------------------------------------------------
[?] APA INI?
------------------------------------------------------------
Ini adalah script Python sederhana untuk mengirim paket Deauthentication (Deauth)
menggunakan library Scapy. Fungsinya untuk memutuskan koneksi klien dari Wi-Fi
secara paksa dengan memalsukan paket manajemen dari Router.

------------------------------------------------------------
[#] SYARAT (REQUIREMENTS)
------------------------------------------------------------
Sebelum jalanin, pastiin lu punya ini:

1. OS: Linux (Kali, Parrot, Arch, Ubuntu, dll).
   * Gak jalan di Windows (kecuali pake adapter khusus & driver ribet).
2. Python 3.x
3. Library Scapy
4. Wi-Fi Adapter yang support MONITOR MODE & PACKET INJECTION.
5. Akses Root (Sudo).

------------------------------------------------------------
[$] CARA INSTALL
------------------------------------------------------------
1. Install Python (biasanya udah ada di Linux).
2. Install Library Scapy:
   
   Command:
   $ sudo pip install scapy
   
   Atau kalau pake Arch Linux (biar makin ganteng):
   $ sudo pacman -S python-scapy
   
   Bisa Juga pake venv:
   $ sudo python3 -m venv nama_venv
   $ source nama_venv/bin/activate
   $ sudo pip install scapy
------------------------------------------------------------
[>] CARA PAKAI (STEP BY STEP)
------------------------------------------------------------

LANGKAH 1: AKTIFKAN MONITOR MODE
Script ini GAK BAKAL JALAN kalau Wi-Fi card lu masih mode "Managed".
Ubah dulu ke "Monitor".

   $ sudo airmon-ng check kill
   $ sudo airmon-ng start wlan0
   (Ganti 'wlan0' sesuai nama interface lu)

   Cek nama interface baru lu (biasanya jadi wlan0mon):
   $ iwconfig

LANGKAH 2: JALANKAN SCRIPT
Harus pake SUDO!

   $ sudo python3 nama_script.py

   atau tembak filenya:
   $ sudo ./nama_venv/bin/python nama_script.py

LANGKAH 3: ISI DATA
Masukin data sesuai permintaan script:
- Interface: (contoh: wlan0mon)
- BSSID: (MAC Address Router target)
- Client: (MAC Address HP/Laptop korban)
- Jumlah: (Berapa paket? Isi 0 kalau mau unlimited/jebol terus)

------------------------------------------------------------
[X] TROUBLESHOOTING (KALAU ERROR)
------------------------------------------------------------
1. "Permission denied" / "Operation not permitted"
   -> Lu lupa pake 'sudo'.

2. "OSError: Network is down" atau Packet gak ke-kirim
   -> Interface lu belum Monitor Mode atau nama interfacenya salah.

3. "ModuleNotFoundError: No module named 'scapy'"
   -> Install scapy-nya di sistem utama (sudo pip install scapy), 
      jangan di virtual environment kalau lu jalanin pake sudo global.

------------------------------------------------------------
Have fun & Stay Legal!
- Ryee4YOU