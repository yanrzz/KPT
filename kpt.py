import time
import random
from multiprocessing import Pool

TOTAL = 20_000_000          # total titik acak (kecilkan jika terlalu lama)

def hitung_dalam_lingkaran(args):
    jumlah, seed = args
    rnd = random.Random(seed)            # seed beda tiap proses
    dalam = 0
    for _ in range(jumlah):
        x = rnd.random()
        y = rnd.random()
        if x * x + y * y <= 1.0:
            dalam += 1
    return dalam

if __name__ == "__main__":
    print(f"Total titik: {TOTAL:,}\n")

    # SERIAL
    t0 = time.time()
    dalam = hitung_dalam_lingkaran((TOTAL, 0))
    t_serial = time.time() - t0
    print(f"Serial          : {t_serial:.2f} detik | pi = {4 * dalam / TOTAL:.6f}")

    # PARALEL
    for n in [2, 4, 8]:
        tugas = [(TOTAL // n, i + 1) for i in range(n)]   # bagi titik ke n proses
        t0 = time.time()
        with Pool(n) as p:
            hasil = p.map(hitung_dalam_lingkaran, tugas)  # tiap core menembak titik
        t_par = time.time() - t0
        pi = 4 * sum(hasil) / (TOTAL // n * n)            # gabungkan hasil
        sp = t_serial / t_par
        print(f"Paralel {n} core  : {t_par:.2f} detik | pi = {pi:.6f} | speedup {sp:.2f} | efisiensi {sp/n:.2f}")