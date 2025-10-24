# Mendefinisikan tarif dasar untuk setiap kota (Kamus/Dictionary)
tarif_dasar = {
    "Jakarta": 15000,
    "Bandung": 20000,
    "Surabaya": 25000,
    "Luar_Kota": 35000 
}

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung total biaya pengiriman RapidSend berdasarkan berat, kota tujuan, dan opsi asuransi.
    """
    
    # Menentukan biaya asuransi (parameter bawaan asuransi=False)
    biaya_asuransi = 3000 if asuransi else 0
    
    try:
        # Mengambil tarif dasar dari dictionary
        tarif_dasar_kota = tarif_dasar[kota]
        
        # Implementasi Rumus: tarif_dasar[kota] + 2000 * berat_kg + biaya_asuransi
        total_ongkir = tarif_dasar_kota + (2000 * berat_kg) + biaya_asuransi
        
        return total_ongkir

    except KeyError:
        return f"Error: Kota '{kota}' tidak ditemukan dalam tarif dasar."
    except TypeError:
        return "Error: Berat atau format input tidak valid."

# ----------------------------------------------------------------------
# Fungsi untuk Menerima Input dari Pengguna
# ----------------------------------------------------------------------

def input_dan_hitung_ongkir():
    """
    Mengambil input berat, kota, dan status asuransi dari pengguna
    dan kemudian memanggil fungsi hitung_ongkir.
    """
    print("\n--- Kalkulator Ongkir RapidSend ---")
    
    # 1. Input Berat
    while True:
        try:
            berat_input = input("Masukkan berat paket (kg): ")
            if berat_input.lower() == 'm':
                return # Kembali ke main_menu

            berat = float(berat_input) 
            if berat <= 0:
                print("Berat harus lebih dari nol. Coba lagi.")
                continue
            break
        except ValueError:
            print("Input berat tidak valid. Masukkan angka atau 'M' untuk kembali ke menu.")

    # 2. Input Kota
    kota = input("Masukkan kota tujuan (misal: Jakarta, Bandung, Surabaya): ").strip()
    
    # 3. Input Asuransi
    asuransi_input = input("Tambahkan asuransi? (Y/T): ").strip().lower()
    asuransi_aktif = True if asuransi_input == 'y' else False
    
    # Panggil fungsi hitung_ongkir
    hasil_ongkir = hitung_ongkir(berat, kota, asuransi=asuransi_aktif)
    
    print("\n-------------------------------------")
    if isinstance(hasil_ongkir, int) or isinstance(hasil_ongkir, float):
        print(f"Berat: {berat} kg")
        print(f"Kota: {kota}")
        print(f"Asuransi: {'Ya' if asuransi_aktif else 'Tidak'}")
        print(f"Total Ongkir: Rp{hasil_ongkir:,.0f}")
    else:
        # Menampilkan pesan Error dari fungsi hitung_ongkir
        print(f"Perhitungan gagal: {hasil_ongkir}")
    print("-------------------------------------")
    
    # Memberi tahu pengguna bahwa program akan kembali ke menu
    print("Tekan Enter untuk kembali ke Menu Utama...")
    input()


# ----------------------------------------------------------------------
## Fungsi Baru: Menu Utama
# ----------------------------------------------------------------------

def main_menu():
    """
    Menampilkan menu utama dan menjalankan loop tak terbatas (infinite loop) program.
    """
    while True:
        print("\n==================================")
        print("     MENU UTAMA RAPIDSEND     ")
        print("==================================")
        print("1. Hitung Ongkos Kirim")
        print("2. Keluar")
        
        pilihan = input("Masukkan pilihan Anda (1/2): ")
        
        if pilihan == '1':
            # Panggil fungsi untuk input dan perhitungan
            input_dan_hitung_ongkir()
        elif pilihan == '2':
            print("Terima kasih, program Kalkulator Ongkir dihentikan.")
            break # Keluar dari loop while True
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

# Memanggil fungsi menu utama untuk menjalankan program
main_menu()