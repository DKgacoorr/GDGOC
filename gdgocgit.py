# 1. Variabel
# Mendeklarasikan variabel untuk menyimpan input dari pengguna
angka_input = 0 

# Meminta input dari pengguna dan menyimpannya dalam variabel
# Fungsi int() memastikan input adalah bilangan bulat
try:
    angka_input = int(input("Masukkan sebuah bilangan bulat positif: "))
except ValueError:
    # Menangani kasus di mana input bukan bilangan bulat
    print("Input tidak valid. Harap masukkan bilangan bulat.")
    exit()

# 3. Percabangan (Struktur if-else)
# Memeriksa apakah angka_input lebih besar dari 0 (positif)
if angka_input > 0:
    print(f"\nAngka yang dimasukkan adalah {angka_input}. Memulai hitungan mundur:")
    
    # 2. Perulangan (Struktur while)
    # Variabel 'penghitung' digunakan dalam perulangan
    penghitung = angka_input
    
    while penghitung >= 1:
        # Mencetak nilai penghitung saat ini
        print(f"Menghitung... {penghitung}")
        
        # Mengurangi nilai penghitung sebanyak 1 di setiap iterasi
        penghitung -= 1 
        
    print("\nHitungan selesai! Angka mencapai 0.")
    
elif angka_input == 0:
    # Percabangan lain untuk angka 0
    print("Angka yang dimasukkan adalah 0. Tidak ada hitungan mundur yang dilakukan.")

else:
    # Percabangan else (jika angka_input <= 0)
    print("Input harus merupakan bilangan bulat POSITIF. Program berakhir.")