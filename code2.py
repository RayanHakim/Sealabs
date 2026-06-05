# Soal: Mengambil 2 produk teratas yang paling sering muncul berdasarkan jumlah inputnya.

from collections import Counter

def ambil_dua_produk_teratas():
    # 1. Menerima input dari user (misal: laptop,mouse,case laptop,laptop)
    input_user = input("Masukkan nama-nama produk (pisahkan dengan koma): ")
    
    # 2. Pecah input menjadi list dan bersihkan spasi di awal/akhir kata
    produk_list = [item.strip() for item in input_user.split(",")]
    
    # 3. Hitung kemunculan tiap produk menggunakan Counter
    # Contoh hasil: {'laptop': 2, 'mouse': 1, 'case laptop': 1}
    hitung_produk = Counter(produk_list)
    
    # 4. Ambil 2 produk yang paling sering muncul (most common)
    # Fungsi most_common(2) otomatis mengurutkan dari yang paling banyak
    dua_teratas = hitung_produk.most_common(2)
    
    # 5. Ekstrak hanya nama produknya saja untuk output
    hasil_output = [produk for produk, count in dua_teratas]
    
    # 6. Tampilkan hasil sesuai format yang diinginkan (dipisahkan dengan koma)
    print(f"Output proses: {','.join(hasil_output)}")

if __name__ == "__main__":
    # Jalankan fungsi
    ambil_dua_produk_teratas()