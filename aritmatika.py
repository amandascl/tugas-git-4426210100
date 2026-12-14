# Program Aritmatika Sederhana - Versi 2 (Penjumlahan & Pengurangan)
# Mata Kuliah: Logika Pemrograman - TI Universitas Pancasila

def jalankan_kalkulator():
    bilangan_pertama = 25
    bilangan_kedua = 10
    total_penjumlahan = bilangan_pertama + bilangan_kedua
    selisih_pengurangan = bilangan_pertama - bilangan_kedua

    header = "=== PROGRAM ARITMATIKA SEDERHANA ==="
    print(header)
    print(f"Angka 1 : {bilangan_pertama}")
    print(f"Angka 2 : {bilangan_kedua}")
    print(f"Hasil Penjumlahan ({bilangan_pertama} + {bilangan_kedua}) = {total_penjumlahan}")
    print(f"Hasil Pengurangan ({bilangan_pertama} - {bilangan_kedua}) = {selisih_pengurangan}")

if __name__ == "__main__":
    jalankan_kalkulator()