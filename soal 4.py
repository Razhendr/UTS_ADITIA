# Struktur data untuk menyimpan jadwal (List of Dictionaries)
jadwal_kuliah = [
    {"hari": "Senin", "mata_kuliah": "Algoritma Lanjut", "waktu": "08:00 - 10:00"},
    {"hari": "Selasa", "mata_kuliah": "Basis Data", "waktu": "10:00 - 12:00"},
    {"hari": "Senin", "mata_kuliah": "Pemrograman Web", "waktu": "13:00 - 15:00"},
    {"hari": "Rabu", "mata_kuliah": "Kecerdasan Buatan", "waktu": "08:00 - 11:00"},
    {"hari": "Kamis", "mata_kuliah": "Jaringan Komputer", "waktu": "14:00 - 16:00"},
    {"hari": "Selasa", "mata_kuliah": "Struktur Data", "waktu": "13:00 - 15:00"},
]

def jadwal_hari(hari):
    """
    Menampilkan semua mata kuliah yang dijadwalkan pada hari tertentu.
    """
    print(f"\n=== Jadwal untuk Hari {hari.upper()} ===")
    
    jadwal_ditemukan = False
    
    # Pencarian jadwal
    for mata_kuliah in jadwal_kuliah:
        # Pengecekan dilakukan secara case-insensitive
        if mata_kuliah['hari'].lower() == hari.lower():
            print(f"- {mata_kuliah['mata_kuliah']} ({mata_kuliah['waktu']})")
            jadwal_ditemukan = True
            
    if not jadwal_ditemukan:
        print(f"Tidak ada jadwal kuliah yang ditemukan untuk hari {hari}.")


# ----------------------------------------------------------------------
## FUNGSI BARU: Fungsi Input Hari
# ----------------------------------------------------------------------

def input_dan_tampilkan_jadwal():
    """
    Mengambil input nama hari dari pengguna dan memanggil fungsi jadwal_hari.
    """
    print("\n--- Pencarian Jadwal Kuliah ---")
    
    while True:
        # Meminta input hari dari pengguna
        hari_input = input("Masukkan hari yang ingin dicari (atau 'EXIT' untuk keluar): ").strip()
        
        if hari_input.lower() == 'exit':
            print("Pencarian jadwal dihentikan.")
            break
        
        if hari_input:
            # Memanggil fungsi inti untuk menampilkan jadwal
            jadwal_hari(hari_input)
        else:
            print("Input tidak boleh kosong.")

# --- Jalankan Fungsi Input ---
input_dan_tampilkan_jadwal()

# Penjelasan Mekanisme Pencarian:
# "Pencarian dalam kode ini menggunakan perulangan (loop) 'for' untuk memeriksa setiap dictionary (jadwal mata kuliah) satu per satu di dalam list 'jadwal_kuliah' hingga menemukan kecocokan hari."