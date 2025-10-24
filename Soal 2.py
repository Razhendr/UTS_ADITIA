def hitung_setoran():
    """
    Program untuk mencatat 3 setoran mingguan, menjumlahkannya, 
    melakukan validasi input (setoran > 0), dan menentukan kategori total.
    """
    print("\n--- Mulai Pencatatan Setoran ---")
    
    setoran = []
    total_setoran = 0
    input_tidak_valid = False

    # 1) Meminta tiga angka satu per satu
    for i in range(1, 4):
        try:
            # Meminta input dari pengguna
            nilai = input(f"Masukkan setoran minggu ke-{i}: ")
            
            # Tambahan: Cek jika pengguna ingin kembali ke menu
            if nilai.lower() == 'm':
                print("Kembali ke Menu Utama.")
                return # Keluar dari hitung_setoran dan kembali ke main_menu

            nilai = int(nilai) # Ubah input menjadi integer
            
            # 4) Jika ada input <= 0, tampilkan input tidak valid
            if nilai <= 0:
                print("\nERROR: Input tidak valid. Setoran harus lebih dari 0.")
                input_tidak_valid = True
                break 
            
            setoran.append(nilai)
            
        except ValueError:
            print("\nERROR: Masukkan hanya angka bulat atau 'M' untuk Menu.")
            input_tidak_valid = True
            break
            
    # Lakukan perhitungan dan output hanya jika semua input valid
    if not input_tidak_valid and len(setoran) == 3:
        # 2) Menjumlahkan semuanya
        total_setoran = sum(setoran)
        
        print("\n--- Hasil ---")
        print(f"Total setoran dari 3 minggu: Rp{total_setoran:,}")

        # 3) Menentukan kategori total
        if total_setoran < 300000:
            kategori = "rendah"
        elif total_setoran < 600000:
            kategori = "sedang"
        else: # total_setoran >= 600000
            kategori = "tinggi"
            
        print(f"Kategori setoran: {kategori.upper()}")
        
    print("\n--- Pencatatan Selesai, Kembali ke Menu Utama ---")


def main_menu():
    """
    Menampilkan menu utama dan menjalankan loop program.
    """
    while True:
        print("\n==============================")
        print("    MENU UTAMA KOPERASI    ")
        print("==============================")
        print("1. Mulai Pencatatan Setoran")
        print("2. Keluar")
        
        pilihan = input("Masukkan pilihan Anda (1/2): ")
        
        if pilihan == '1':
            hitung_setoran()
        elif pilihan == '2':
            print("Terima kasih, program dihentikan.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

# Memanggil fungsi menu utama untuk menjalankan program
main_menu()