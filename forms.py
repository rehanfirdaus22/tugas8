# forms.py
# Definisi form memakai Flask-WTF. Setiap field adalah atribut class beserta validatornya.

from flask_wtf import FlaskForm
from wtforms import IntegerField, PasswordField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import (
    DataRequired, Email, InputRequired, Length, NumberRange, Optional, Regexp, ValidationError
)

from data import MATAKULIAH, NILAI_PILIHAN


class AngkaField(IntegerField):
    """IntegerField dengan pesan galat berbahasa Indonesia."""

    def process_formdata(self, valuelist):
        if not valuelist or valuelist[0] == "":
            self.data = None  # kosong ditangani validator InputRequired
            return
        try:
            self.data = int(valuelist[0])
        except ValueError:
            self.data = None
            raise ValueError("Harus berupa angka bulat.")


class KontakForm(FlaskForm):
    """Form publik: kontak / pesan."""

    nama = StringField("Nama lengkap", validators=[
        DataRequired(message="Nama wajib diisi."),
        Length(min=3, max=50, message="Nama harus 3 sampai 50 karakter."),
    ])
    email = StringField("Email", validators=[
        DataRequired(message="Email wajib diisi."),
        Email(message="Format email tidak valid."),
    ])
    telepon = StringField("Nomor HP (boleh dikosongkan)", validators=[
        Optional(),
        Regexp(r"^(\+62|62|0)8[1-9][0-9]{7,10}$",
               message="Nomor HP tidak valid. Contoh: 081234567890."),
    ])
    subjek = SelectField("Subjek", choices=[
        ("", "Pilih subjek"),
        ("pertanyaan", "Pertanyaan"),
        ("kolaborasi", "Kolaborasi"),
        ("saran", "Saran"),
    ], validators=[DataRequired(message="Pilih salah satu subjek.")])
    pesan = TextAreaField("Pesan", validators=[
        DataRequired(message="Pesan wajib diisi."),
        Length(min=10, max=500, message="Pesan harus 10 sampai 500 karakter."),
    ])
    submit = SubmitField("Kirim pesan")


class MatakuliahForm(FlaskForm):
    """Form admin: tambah matakuliah."""

    nama = StringField("Nama matakuliah", validators=[
        DataRequired(message="Nama matakuliah wajib diisi."),
        Length(min=3, max=60, message="Nama harus 3 sampai 60 karakter."),
    ])
    semester = AngkaField("Semester", validators=[
        InputRequired(message="Semester wajib diisi."),
        NumberRange(min=1, max=8, message="Semester harus antara 1 sampai 8."),
    ])
    nilai = SelectField("Nilai", choices=NILAI_PILIHAN, validators=[
        DataRequired(message="Pilih nilai huruf."),
    ])
    submit = SubmitField("Simpan")

    # Validator kustom: dijalankan otomatis untuk field bernama "nama"
    def validate_nama(self, field):
        nama = field.data.strip().upper()
        for mk in MATAKULIAH:
            if mk["nama"] == nama and mk["semester"] == self.semester.data:
                raise ValidationError("Matakuliah ini sudah ada di semester tersebut.")


class LoginForm(FlaskForm):
    """Form login (publik)."""

    username = StringField("Username", validators=[
        DataRequired(message="Username wajib diisi."),
        Length(max=50, message="Username terlalu panjang."),
    ])
    password = PasswordField("Password", validators=[
        DataRequired(message="Password wajib diisi."),
    ])
    submit = SubmitField("Login")