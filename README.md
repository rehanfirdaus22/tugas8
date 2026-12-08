# Profil Rehan Firdaus (Flask)

Tugas Individu 6 sampai 8: website profil dengan Flask, form (Flask-WTF), login berbasis session,
peran (admin dan member), API dengan token JWT, dan siap di-deploy.

## 1. Menjalankan di komputer sendiri

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python buat_env.py        # membuat file .env (kunci acak + password akun uji)
python app.py
```

Buka http://127.0.0.1:5000. Catat akun uji yang ditampilkan `buat_env.py`.

Cara manual (tanpa `buat_env.py`): salin `.env.example` menjadi `.env`, lalu isi `SECRET_KEY` dan
`JWT_SECRET_KEY` dengan hasil `python -c "import secrets; print(secrets.token_hex(32))"`,
serta `ADMIN_PASSWORD` dan `MEMBER_PASSWORD` (minimal 8 karakter).

**File `.env` tidak boleh di-push ke GitHub** (sudah ada di `.gitignore`). Yang di-push hanya `.env.example`.

## 2. Halaman dan hak akses

| Alamat | Siapa yang boleh |
|---|---|
| `/`, `/pencapaian`, `/kontak`, `/login` | Semua orang |
| `/akun` | Sudah login (admin atau member) |
| `/pesan-saya` | Hanya member |
| `/admin`, `/admin/matakuliah`, `/admin/matakuliah/tambah`, `/admin/pesan` | Hanya admin |

Belum login: diarahkan ke `/login`. Sudah login tetapi peran salah: halaman 403.

## 3. API dengan token JWT

```
# 1. Login, dapatkan token
curl -X POST http://127.0.0.1:5000/api/login -H "Content-Type: application/json" -d "{\"username\":\"member\",\"password\":\"PASSWORD_MEMBER\"}"

# 2. Pakai token (ganti TOKEN)
curl http://127.0.0.1:5000/api/profil -H "Authorization: Bearer TOKEN"
curl http://127.0.0.1:5000/api/matakuliah -H "Authorization: Bearer TOKEN"
curl http://127.0.0.1:5000/api/pesan -H "Authorization: Bearer TOKEN"     # hanya token admin
```

| Endpoint | Token | Hasil |
|---|---|---|
| `POST /api/login` | tidak perlu | access_token (berlaku 1 jam) |
| `GET /api/profil` | wajib | username dan peran |
| `GET /api/matakuliah` | wajib | daftar matakuliah |
| `GET /api/pesan` | wajib, peran admin | pesan masuk |

Tanpa token: 401. Token salah atau diubah: 422. Token kedaluwarsa: 401. Peran tidak sesuai: 403.

## 4. Deploy ke Render (HTTPS otomatis)

1. Push project ke GitHub (pastikan `.env` tidak ikut, dan `requirements.txt` ada).
2. Di render.com: **New > Web Service**, hubungkan repository GitHub.
3. Isi pengaturan:
   - Language: **Python 3**
   - Branch: **main**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Instance type: **Free**
4. Buka **Environment**, tambahkan variabel berikut:

   | Key | Nilai |
   |---|---|
   | `SECRET_KEY` | kunci acak baru (`python -c "import secrets; print(secrets.token_hex(32))"`) |
   | `JWT_SECRET_KEY` | kunci acak lain |
   | `ADMIN_PASSWORD` | password admin untuk server (minimal 8 karakter) |
   | `MEMBER_PASSWORD` | password member untuk server |
   | `SESSION_COOKIE_SECURE` | `1` |

   Jangan isi `FLASK_DEBUG` di server. File `.python-version` di project sudah menetapkan Python 3.12.
5. Klik **Create Web Service**, tunggu build selesai, lalu buka `https://nama-app.onrender.com`.
6. Uji: login admin, login member, buka `/admin` sebagai member (harus 403), dan coba API dengan `curl`.

Catatan: paket gratis "tidur" saat tidak dipakai, jadi akses pertama bisa lambat. Data (matakuliah dan pesan) disimpan
di memori, sehingga kembali seperti awal setiap aplikasi restart atau deploy ulang. Cek kebijakan terbaru Render
di render.com/docs.

### Alternatif: PythonAnywhere
1. Buat akun, buka **Bash console**, lalu `git clone` repository-mu.
2. `mkvirtualenv profil --python=python3.12`, lalu `pip install -r requirements.txt`.
3. Buat file `.env` di folder project (isi seperti `.env.example`, dengan `SESSION_COOKIE_SECURE=1`).
4. Tab **Web**: Add a new web app > Manual configuration > pilih versi Python, isi path virtualenv.
5. Buka file WSGI dan ganti isi bagian Flask dengan:
   ```python
   import sys
   path = "/home/USERNAMEKAMU/NAMA_FOLDER_PROJECT"
   if path not in sys.path:
       sys.path.insert(0, path)
   from app import app as application
   ```
6. Klik **Reload**. Alamat: `https://usernamekamu.pythonanywhere.com`.

## 5. Struktur

```
profil_flask/
├── app.py            route, login/logout, API JWT
├── config.py         konfigurasi dari environment variable
├── users.py          data pengguna (password ter-hash)
├── auth.py           decorator login_required dan role_required
├── forms.py          form Flask-WTF
├── data.py           data sementara
├── buat_env.py       pembuat file .env
├── .env.example      contoh isi .env (tanpa rahasia)
├── requirements.txt, .python-version, .gitignore
├── templates/        base, partials, admin, dan halaman lain
└── static/           css, js, img
```
