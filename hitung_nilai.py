# Program Hitung Nilai
# Menghitung rata-rata nilai dan status kelulusan mahasiswa.

nilai = [80, 75, 90, 65]
batas_lulus = 60

rata_rata = sum(nilai) / 3

print("Nilai:", nilai)
print("Rata-rata:", round(rata_rata, 2))

if rata_rata >= batas_lulus:
    print("Status: LULUS")
else:
    print("Status: TIDAK LULUS")
