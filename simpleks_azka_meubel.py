# Program Simpleks (maksimasi, batasan <=) - UMKM Azka Meubel
# Catatan: data telah dimodifikasi untuk keperluan pemodelan akademik.

produk = ["Lemari", "Kursi"]
keuntungan = [500, 300]            # ribu rupiah per unit
batasan = [
    ("Waktu pengrajin (hari)", [24, 12], 156),
    ("Kayu jati (m3)", [0.4, 0.05], 4),
    ("Permintaan kursi (unit)", [0, 1], 7),
]

def simpleks(c, batasan):
    n, m = len(c), len(batasan)
    nama = ["x1", "x2", "S1", "S2", "S3"]
    tabel = [[-v for v in c] + [0] * m + [0]]
    for i, (_, koef, kapasitas) in enumerate(batasan):
        slack = [1 if j == i else 0 for j in range(m)]
        tabel.append(koef + slack + [kapasitas])
    basis = [n + i for i in range(m)]

    iterasi = 0
    while True:
        print(f"\nIterasi {iterasi}")
        print(f"{'Basis':<6}" + "".join(f"{v:>10}" for v in nama + ['NK']))
        label = ["Z"] + [nama[b] for b in basis]
        for l, baris in zip(label, tabel):
            print(f"{l:<6}" + "".join(f"{v:>10.3f}" for v in baris))

        # kolom kunci: nilai Z paling negatif
        kolom = min(range(n + m), key=lambda j: tabel[0][j])
        if tabel[0][kolom] >= -1e-9:
            break
        # baris kunci: rasio positif terkecil
        rasio = [(tabel[i][-1] / tabel[i][kolom], i)
                 for i in range(1, m + 1) if tabel[i][kolom] > 1e-9]
        if not rasio:
            raise ValueError("Solusi tidak terbatas")
        _, baris = min(rasio)
        print(f"Masuk: {nama[kolom]}, keluar: {nama[basis[baris - 1]]}")

        pivot = tabel[baris][kolom]
        tabel[baris] = [v / pivot for v in tabel[baris]]
        for i in range(m + 1):
            if i != baris:
                f = tabel[i][kolom]
                tabel[i] = [a - f * b for a, b in zip(tabel[i], tabel[baris])]
        basis[baris - 1] = kolom
        iterasi += 1

    solusi = [0] * n
    for i, b in enumerate(basis):
        if b < n:
            solusi[b] = tabel[i + 1][-1]
    return solusi, tabel[0][-1]

solusi, z = simpleks(keuntungan, batasan)

print("\n=== HASIL OPTIMAL (per 6 bulan) ===")
for p, jumlah in zip(produk, solusi):
    print(f"{p:<8}: {jumlah:.2f} unit")
print(f"Keuntungan maksimum: Rp{z * 1000:,.0f}".replace(",", "."))
print("\nPemakaian sumber daya:")
for nama_b, koef, kapasitas in batasan:
    pakai = sum(k * x for k, x in zip(koef, solusi))
    print(f"- {nama_b}: {pakai:.2f} dari {kapasitas} (sisa {kapasitas - pakai:.2f})")
