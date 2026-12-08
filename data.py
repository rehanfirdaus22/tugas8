# data.py
# Data sementara disimpan dalam list Python (nanti diganti database pada pertemuan 14).

# Bobot nilai huruf (skala empat)
BOBOT_NILAI = {"A": 4, "AB": 3.5, "B": 3, "BC": 2.5, "C": 2, "D": 1, "E": 0}

MATAKULIAH = [
    {"id": 1, "nama": "ALJABAR LINIER", "semester": 1, "nilai": "AB"},
    {"id": 2, "nama": "BAHASA INGGRIS", "semester": 1, "nilai": "A"},
    {"id": 3, "nama": "DASAR PEMROGRAMAN", "semester": 1, "nilai": "AB"},
    {"id": 4, "nama": "ETIKA PENGEMBANGAN TEKNOLOGI SIBER", "semester": 1, "nilai": "A"},
    {"id": 5, "nama": "KALKULUS", "semester": 1, "nilai": "A"},
    {"id": 6, "nama": "KONSEP DAN FONDASI SISTEM INFORMASI", "semester": 1, "nilai": "AB"},
    {"id": 7, "nama": "MATEMATIKA DISKRIT", "semester": 1, "nilai": "AB"},
    {"id": 8, "nama": "SISTEM OPERASI", "semester": 1, "nilai": "B"},
    {"id": 9, "nama": "ALGORITMA DAN STRUKTUR DATA", "semester": 2, "nilai": "AB"},
    {"id": 10, "nama": "ARSITEKTUR DAN ORGANISASI KOMPUTER", "semester": 2, "nilai": "AB"},
    {"id": 11, "nama": "INTERAKSI MANUSIA KOMPUTER", "semester": 2, "nilai": "AB"},
    {"id": 12, "nama": "PEMROGRAMAN BERORIENTASI OBJEK", "semester": 2, "nilai": "A"},
    {"id": 13, "nama": "SISTEM BASIS DATA", "semester": 2, "nilai": "AB"},
    {"id": 14, "nama": "STATISTIKA DAN PROBABILITAS", "semester": 2, "nilai": "B"},
    {"id": 15, "nama": "TEKNOLOGI INFORMASI DAN APLIKASI BISNIS BERKEMBANG", "semester": 2, "nilai": "AB"},
]

# Pilihan nilai untuk form tambah matakuliah (kosong = belum dipilih)
NILAI_PILIHAN = [("", "Pilih nilai")] + [(huruf, huruf) for huruf in BOBOT_NILAI]

# Pesan dari form kontak (disimpan di memori, tampil di admin)
PESAN_MASUK = []