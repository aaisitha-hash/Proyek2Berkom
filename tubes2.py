# Smart Canteen Queue System
# Simulasi antrean kantin prasmanan: menyarankan tetap atau pindah kantin
# berdasarkan waktu tunggu + waktu berjalan & dengan ambang penghematan 5 menit.

KANTIN = ["Fastfood", "Sate", "Cirebon", "Jawa", "Al Wasath", "KOICA"]
LOKASI = [0, 0, 0, 0, 1, 2]          #0 = GKU 2, 1 = Al Wasath, 2 = KOICA
DURASI = [3, 4, 3, 2, 2, 3]          #menit pelayanan per orang
JALAN = [
    [0, 5, 8],                       #dari GKU 2
    [5, 0, 3],                       #dari Al Wasath
    [8, 3, 0],                       #dari KOICA
]
AMBANG = 5                           #menit
JUMLAH = len(KANTIN)

def baca_angka(pesan, minimum, maksimum):
    while True:
        teks = input(pesan)
        if not teks.isdigit():          
            print("Masukan harus berupa bilangan bulat.")
            continue
        nilai = int(teks)
        if nilai < minimum or nilai > maksimum:
            print(f"Masukan harus antara {minimum} dan {maksimum}.")
            continue
        return nilai


def hitung_tunggu(antrean):
    tunggu = []
    for i in range(JUMLAH):
        tunggu.append(antrean[i] * DURASI[i])
    return tunggu

def hitung_jalan(asal):
    jalan_ke = []
    for i in range(JUMLAH):
        jalan_ke.append(JALAN[LOKASI[asal]][LOKASI[i]])
    return jalan_ke

def hitung_total(tunggu, jalan_ke):
    total = []
    for i in range(JUMLAH):
        total.append(tunggu[i] + jalan_ke[i])
    return total


def cari_tercepat(asal, total): #loop untuk cari outcome yg terefisien
    terbaik = asal
    for i in range(JUMLAH):
        if total[i] < total[terbaik]:
            terbaik = i
    return terbaik


def tampilkan_tabel(antrean, tunggu, jalan_ke, total): #bikin tabel kantin, antrean, and waktu tunggu setiap kantin
    print()
    print(f"{'Kantin':<12}{'Antrean':>8}{'Tunggu':>8}{'Jalan':>8}{'Total':>8}")
    for i in range(JUMLAH):
        print(f"{KANTIN[i]:<12}{antrean[i]:>8}{tunggu[i]:>8}{jalan_ke[i]:>8}{total[i]:>8}")
    print()

def main():
    print("SMART CANTEEN QUEUE SYSTEM")
    print("Daftar kantin:")
    for i in range(JUMLAH):
        print(f"{i + 1}. {KANTIN[i]}")

    asal = baca_angka("Kamu sedang di kantin nomor: ", 1, JUMLAH) - 1

    antrean = []
    for i in range(JUMLAH):
        antrean.append(baca_angka(f"Jumlah orang mengantre di {KANTIN[i]}: ", 0, 500))

    tunggu   = hitung_tunggu(antrean)
    jalan_ke = hitung_jalan(asal)
    total    = hitung_total(tunggu, jalan_ke)

    terbaik = cari_tercepat(asal, total)
    selisih = total[asal] - total[terbaik]

    tampilkan_tabel(antrean, tunggu, jalan_ke, total)

    if selisih >= AMBANG:
        print(f"Rekomendasi: pindah ke Kantin {KANTIN[terbaik]}, "
              f"total {total[terbaik]} menit, hemat {selisih} menit.")
    else:
        print(f"Rekomendasi: tetap di Kantin {KANTIN[asal]}, "
              f"tunggu sekitar {tunggu[asal]} menit.")


main()