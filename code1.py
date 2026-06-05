# Soal: Menerima input deretan angka, lalu menampilkan proses perkalian beserta hasil akhirnya.

def hitung_perkalian_berantai():
    # 1. Menerima input dari user (misal: 1,5,3,2)
    input_user = input("Masukkan angka (pisahkan dengan koma): ")
    
    # 2. Memecah string input berdasarkan koma dan mengubahnya menjadi list berisi integer
    # strip() digunakan untuk menghilangkan spasi yang tidak sengaja terketik
    angka_list = [int(x.strip()) for x in input_user.split(",")]
    
    # 3. Hitung hasil total perkaliannya
    total = 1
    for angka in angka_list:
        total *= angka
        
    # 4. Membuat format teks proses perkalian (menggabungkan angka dengan karakter '*')
    # Berdasarkan contoh: [1, 5, 3, 2] akan berubah menjadi string "1*5*3*2"
    proses_teks = "*".join(str(x) for x in angka_list)
    
    # 5. Tampilkan output sesuai format yang diinginkan
    print(f"Output proses: {proses_teks}")
    print(f"Hasil akhir  : {total}")

if __name__ == "__main__":
    # Jalankan fungsi
    hitung_perkalian_berantai()