# users.py
# Data pengguna sementara disimpan di dictionary (pada pertemuan 14 dipindahkan ke database).
# Password awal dibaca dari environment variable, lalu langsung di-hash.
# Yang tersimpan hanya hash, jadi password asli tidak ada di dalam kode maupun di memori setelah ini.

import os

from werkzeug.security import generate_password_hash

from config import wajib


def _password(nama):
    password = wajib(nama)
    if len(password) < 8:
        raise RuntimeError(f"{nama} terlalu pendek (minimal 8 karakter).")
    return password


ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
MEMBER_USERNAME = os.environ.get("MEMBER_USERNAME", "member")

USERS = {
    ADMIN_USERNAME: {
        "nama": "Administrator",
        "email": "admin@contoh.com",
        "role": "admin",
        "password": generate_password_hash(_password("ADMIN_PASSWORD")),
    },
    MEMBER_USERNAME: {
        "nama": "Member Uji",
        "email": "member@contoh.com",
        "role": "member",
        "password": generate_password_hash(_password("MEMBER_PASSWORD")),
    },
}
