# buat_env.py
# Membuat file .env berisi kunci acak dan password akun uji.
# Cara pakai (dari folder proyek):  python buat_env.py

import getpass
import secrets
from pathlib import Path

LOKASI = Path(__file__).parent / ".env"


def minta_password(label):
    """Meminta password; bila dikosongkan, dibuatkan password acak."""
    while True:
        nilai = getpass.getpass(f"Password {label} (kosongkan untuk dibuat otomatis): ").strip()
        if not nilai:
            return secrets.token_urlsafe(9)  # 12 karakter acak
        if len(nilai) >= 8:
            return nilai
        print("  Minimal 8 karakter, coba lagi.")


def main():
    if LOKASI.exists():
        jawab = input(".env sudah ada. Timpa? (y/n): ").strip().lower()
        if jawab != "y":
            print("Dibatalkan, .env tidak diubah.")
            return

    admin = minta_password("admin")
    member = minta_password("member")

    isi = (
        f"SECRET_KEY={secrets.token_hex(32)}\n"
        f"JWT_SECRET_KEY={secrets.token_hex(32)}\n"
        "ADMIN_USERNAME=admin\n"
        f"ADMIN_PASSWORD={admin}\n"
        "MEMBER_USERNAME=member\n"
        f"MEMBER_PASSWORD={member}\n"
        "FLASK_DEBUG=1\n"
        "SESSION_COOKIE_SECURE=0\n"
    )
    LOKASI.write_text(isi, encoding="utf-8")

    print("\nFile .env berhasil dibuat.")
    print("Catat akun uji ini untuk dikumpulkan di LMS:")
    print(f"  admin  -> username: admin   | password: {admin}")
    print(f"  member -> username: member  | password: {member}")
    print("\nIngat: .env tidak boleh di-push ke GitHub (sudah masuk .gitignore).")


if __name__ == "__main__":
    main()
