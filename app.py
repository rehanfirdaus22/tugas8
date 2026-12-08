# app.py
# Tugas Individu 6: website profil (Tugas Individu 1-2) diintegrasikan ke Flask.
# Halaman: Beranda, Pencapaian, Dashboard Admin, dan Data Matakuliah (admin).
# Tugas Individu 8: login session, peran (role), API dengan JWT, dan konfigurasi dari environment variable.

import os
from datetime import datetime

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for
from flask_jwt_extended import (
    JWTManager, create_access_token, get_jwt, get_jwt_identity, jwt_required
)
from flask_wtf.csrf import CSRFError, CSRFProtect
from werkzeug.security import check_password_hash, generate_password_hash

from auth import login_required, role_required, user_saat_ini
from config import Config
from data import BOBOT_NILAI, MATAKULIAH, PESAN_MASUK
from forms import KontakForm, LoginForm, MatakuliahForm
from users import USERS

app = Flask(__name__)

# Seluruh konfigurasi rahasia (SECRET_KEY, JWT_SECRET_KEY, dst.) dibaca dari environment variable lewat config.py
app.config.from_object(Config)

# Melindungi semua request POST dengan token CSRF, termasuk form HTML biasa (tanpa FlaskForm)
csrf = CSRFProtect(app)

# Mengaktifkan autentikasi berbasis token JWT untuk endpoint /api/...
jwt = JWTManager(app)

NAMA_SITUS = "Profil Rehan Firdaus"

# Hash palsu: dipakai saat username tidak ditemukan, supaya waktu responsnya tetap mirip
HASH_PALSU = generate_password_hash("password-palsu")

# Warna lencana Bootstrap untuk tiap nilai
WARNA_NILAI = {
    "A": "success", "AB": "primary", "B": "secondary",
    "BC": "info", "C": "warning", "D": "danger", "E": "dark",
}


# ---------- Filter dan variabel global untuk template ----------
@app.template_filter("warna_nilai")
def warna_nilai(nilai):
    """{{ 'AB' | warna_nilai }} menghasilkan nama warna Bootstrap, misalnya 'primary'."""
    return WARNA_NILAI.get(nilai, "secondary")


@app.context_processor
def data_global():
    return {"nama_situs": NAMA_SITUS}


# ---------- Fungsi bantu ----------
def hitung_statistik():
    """Menghitung ringkasan untuk stat card di dashboard."""
    total = len(MATAKULIAH)
    rata_bobot = sum(BOBOT_NILAI[mk["nilai"]] for mk in MATAKULIAH) / total if total else 0
    jumlah_a = sum(1 for mk in MATAKULIAH if mk["nilai"] == "A")
    jumlah_semester = len({mk["semester"] for mk in MATAKULIAH})

    return [
        {"label": "Total Matakuliah", "nilai": total, "warna": "primary",
         "ket": "yang sudah ditempuh"},
        {"label": "Rata-rata Bobot", "nilai": f"{rata_bobot:.2f}", "warna": "success",
         "ket": "belum memperhitungkan SKS"},
        {"label": "Nilai A", "nilai": jumlah_a, "warna": "warning",
         "ket": "matakuliah bernilai A"},
        {"label": "Semester", "nilai": jumlah_semester, "warna": "info",
         "ket": "semester yang tercatat"},
    ]


def matakuliah_dengan_bobot():
    """Salinan data matakuliah yang ditambah kolom bobot."""
    return [{**mk, "bobot": BOBOT_NILAI[mk["nilai"]]} for mk in MATAKULIAH]


def id_matakuliah_baru():
    return max((mk["id"] for mk in MATAKULIAH), default=0) + 1


def halaman_awal(role):
    """Tujuan setelah login: admin ke dashboard, peran lain ke halaman akun."""
    return "admin_dashboard" if role == "admin" else "akun"


# ---------- Autentikasi: login dan logout (berbasis session) ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if user_saat_ini():
        return redirect(url_for(halaman_awal(session.get("role"))))

    form = LoginForm()
    if form.validate_on_submit():
        username = form.username.data.strip()
        user = USERS.get(username)

        # Password dicek terhadap hash, bukan dibandingkan sebagai teks biasa
        cocok = check_password_hash(user["password"] if user else HASH_PALSU, form.password.data)

        if user and cocok:
            session.clear()  # session lama dibuang (mencegah session fixation)
            session["username"] = username
            session["role"] = user["role"]
            session["nama"] = user["nama"]
            flash(f"Selamat datang, {user['nama']}!", "success")
            return redirect(url_for(halaman_awal(user["role"])))

        # Pesan sama untuk username salah maupun password salah
        flash("Username atau password salah.", "danger")

    return render_template("login.html", form=form)


# Logout memakai POST (dengan token CSRF), bukan link biasa
@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("Kamu sudah logout.", "info")
    return redirect(url_for("login"))


# ---------- Route halaman publik ----------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/pencapaian")
def pencapaian():
    return render_template("pencapaian.html")


# Form 1 (publik): kontak. GET menampilkan form, POST memprosesnya.
@app.route("/kontak", methods=["GET", "POST"])
def kontak():
    form = KontakForm()
    pengguna = user_saat_ini()

    # Pengguna yang sudah login mendapat nama dan email terisi otomatis
    if request.method == "GET" and pengguna:
        form.nama.data = pengguna["nama"]
        form.email.data = pengguna["email"]

    # True hanya jika request POST, semua validator lolos, dan token CSRF benar
    if form.validate_on_submit():
        PESAN_MASUK.append({
            "waktu": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "username": pengguna["username"] if pengguna else None,
            "nama": form.nama.data.strip(),
            "email": form.email.data.strip(),
            "telepon": form.telepon.data or "-",
            "subjek": dict(form.subjek.choices)[form.subjek.data],
            "pesan": form.pesan.data.strip(),
        })
        flash(f"Terima kasih, {form.nama.data.strip()}! Pesanmu sudah terkirim.", "success")
        return redirect(url_for("kontak"))  # PRG: refresh tidak mengirim ulang data

    # GET, atau POST yang gagal validasi: form ditampilkan lagi lengkap dengan pesan error
    return render_template("kontak.html", form=form)


# ---------- Halaman untuk pengguna yang sudah login ----------
@app.route("/akun")
@login_required
def akun():
    return render_template("akun.html", user=user_saat_ini())


# Hanya untuk peran member: admin yang membuka halaman ini mendapat 403
@app.route("/pesan-saya")
@login_required
@role_required("member")
def pesan_saya():
    milik_saya = [p for p in PESAN_MASUK if p.get("username") == session["username"]]
    return render_template("pesan_saya.html", daftar=milik_saya[::-1])  # terbaru di atas


# ---------- Route halaman admin (login + peran admin) ----------
@app.route("/admin")
@login_required
@role_required("admin")
def admin_dashboard():
    terbaru = matakuliah_dengan_bobot()[-5:][::-1]  # lima data terakhir, yang terbaru di atas
    return render_template(
        "admin/dashboard.html", statistik=hitung_statistik(), terbaru=terbaru
    )


@app.route("/admin/matakuliah")
@login_required
@role_required("admin")
def admin_matakuliah():
    return render_template("admin/matakuliah.html", daftar=matakuliah_dengan_bobot())


# Form 2 (admin): tambah matakuliah
@app.route("/admin/matakuliah/tambah", methods=["GET", "POST"])
@login_required
@role_required("admin")
def admin_tambah_matakuliah():
    form = MatakuliahForm()

    if form.validate_on_submit():
        MATAKULIAH.append({
            "id": id_matakuliah_baru(),
            "nama": form.nama.data.strip().upper(),
            "semester": form.semester.data,
            "nilai": form.nilai.data,
        })
        flash(f'Matakuliah "{form.nama.data.strip().upper()}" berhasil ditambahkan.', "success")
        return redirect(url_for("admin_dashboard"))  # PRG: data baru tampil di tabel dashboard

    return render_template("admin/tambah_matakuliah.html", form=form)


# Form 3 (admin): hapus. Hanya menerima POST dan dilindungi token CSRF dari CSRFProtect.
@app.route("/admin/matakuliah/<int:mk_id>/hapus", methods=["POST"])
@login_required
@role_required("admin")
def admin_hapus_matakuliah(mk_id):
    for mk in MATAKULIAH:
        if mk["id"] == mk_id:
            MATAKULIAH.remove(mk)
            flash(f'Matakuliah "{mk["nama"]}" telah dihapus.', "warning")
            return redirect(url_for("admin_matakuliah"))
    abort(404)


@app.route("/admin/pesan")
@login_required
@role_required("admin")
def admin_pesan():
    return render_template("admin/pesan.html", daftar=PESAN_MASUK[::-1])  # terbaru di atas


# ---------- API dengan token JWT ----------
# API memakai token di header, bukan cookie, jadi dikecualikan dari pemeriksaan CSRF
@app.route("/api/login", methods=["POST"])
@csrf.exempt
def api_login():
    data = request.get_json(silent=True) or {}
    user = USERS.get (str(data.get("username", "")))

    cocok = check_password_hash(user["password"] if user else HASH_PALSU, str(data.get("password", "")))
    if not user or not cocok:
        return {"msg": "Username atau password salah."}, 401

    token = create_access_token(identity=data["username"], additional_claims={"role": user["role"]})
    return {"access_token": token, "token_type": "Bearer", "expires_in": 3600}


# Dilindungi token: tanpa token 401, token salah 422, token kedaluwarsa 401
@app.route("/api/profil")
@jwt_required()
def api_profil():
    return {"username": get_jwt_identity(), "role": get_jwt()["role"]}


@app.route("/api/matakuliah")
@jwt_required()
def api_matakuliah():
    return {"jumlah": len(MATAKULIAH), "data": matakuliah_dengan_bobot()}


# Dilindungi token dan peran: hanya token milik admin yang boleh membaca pesan masuk
@app.route("/api/pesan")
@jwt_required()
def api_pesan():
    if get_jwt()["role"] != "admin":
        return {"msg": "Hanya untuk admin yang boleh mengakses data ini."}, 403
    return {"jumlah": len(PESAN_MASUK), "data": PESAN_MASUK}


# ---------- Halaman error ----------
@app.errorhandler(403)
def akses_ditolak(error):
    return render_template("403.html"), 403


@app.errorhandler(404)
def halaman_tidak_ditemukan(error):
    return render_template("404.html"), 404


# Token CSRF hilang, salah, atau kedaluwarsa
@app.errorhandler(CSRFError)
def csrf_gagal(error):
    return render_template("400.html", alasan=error.description), 400


if __name__ == "__main__":
    # Debug hanya menyala bila FLASK_DEBUG=1 (di file .env lokal). Di produksi dipakai gunicorn, bukan baris ini.
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
