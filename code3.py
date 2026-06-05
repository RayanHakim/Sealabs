# Soal: Mengubah teks penyebutan angka Bahasa Indonesia menjadi angka integer murni.
# Solusi Mandiri: Tanpa library eksternal, aman digunakan saat ujian/offline.

def teks_ke_angka_indonesia(teks: str) -> int:
    # 1. Kamus dasar angka satuan
    kamus = {
        "nol": 0, "satu": 1, "dua": 2, "tiga": 3, "empat": 4,
        "lima": 5, "enam": 6, "tujuh": 7, "delapan": 8, "sembilan": 9,
        "sepuluh": 10, "sebelas": 11, "seratus": 100
    }
    
    # Bersihkan teks input
    kata_kata = teks.strip().lower().split()
    
    # Kasus khusus jika inputnya cuma 1 kata dan ada di kamus (Contoh: "lima")
    if len(kata_kata) == 1 and kata_kata[0] in kamus:
        return kamus[kata_kata[0]]
        
    total = 0
    temp = 0
    
    # 2. Algoritma parsing kata demi kata untuk angka kompleks (belasan, puluhan, ratusan)
    for kata in kata_kata:
        if kata in kamus:
            temp = kamus[kata]
        elif kata == "belas":
            total += (temp + 10)
            temp = 0
        elif kata == "puluh":
            total += (temp * 10)
            temp = 0
        elif kata == "ratus":
            if temp == 0:  # Untuk kasus kata "seratus" yang berdiri sendiri
                total += 100
            else:
                total += (temp * 100)
            temp = 0
            
    total += temp
    return total

def main():
    # Menerima input dari user
    input_user = input("Masukkan huruf angka (misal: lima / dua puluh lima): ")
    
    try:
        hasil = teks_ke_angka_indonesia(input_user)
        print(f"Output proses: {hasil}")
    except Exception:
        print("Output proses: Format teks angka tidak dikenali")

if __name__ == "__main__":
    main()