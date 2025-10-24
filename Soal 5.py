import os
import csv
import json
import logging

# --- 1) Setup Logging ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# --- 2) Membuat folder data ---
folder = "data"
if not os.path.exists(folder):
    os.makedirs(folder)
    logging.info("Folder 'data' berhasil dibuat.")
else:
    logging.info("Folder 'data' sudah ada, lanjut.")

# --- 3) Menulis file CSV ---
csv_path = os.path.join(folder, "presensi.csv")
data_presensi = [
    ["nim", "nama", "hadir_uts"],
    ["101", "Budi", 1],
    ["102", "Siti", 0],
    ["103", "Andi", 1]
]

try:
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data_presensi)
    logging.info("File CSV berhasil dibuat dan ditulis.")
except Exception as e:
    logging.error(f"Gagal menulis file CSV: {e}")

# --- 4) Membaca CSV dan hitung total hadir ---
try:
    with open(csv_path, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        data = list(reader)
    
    total = len(data)
    hadir = sum(int(row["hadir_uts"]) for row in data)
    persentase = (hadir / total) * 100

    ringkasan = {
        "total_mahasiswa": total,
        "jumlah_hadir": hadir,
        "persentase_hadir": f"{persentase:.2f}%"
    }

    # Simpan ke JSON
    json_path = os.path.join(folder, "ringkasan.json")
    with open(json_path, mode="w", encoding="utf-8") as f:
        json.dump(ringkasan, f, indent=4)

    logging.info("Data ringkasan berhasil disimpan ke JSON.")
except Exception as e:
    logging.error(f"Gagal membaca CSV atau menulis JSON: {e}")