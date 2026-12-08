// script.js
// Tugas Individu 2: Bagian 1 (data dan function), Bagian 2 (DOM dan event),
// serta Pertemuan 6 (jQuery).
//
// Di terminal : node static/js/script.js  (hanya menampilkan hasil olah data di console)
// Di browser  : dimuat oleh halaman Beranda dan Pencapaian pada aplikasi Flask

// =====================================================
// 1. DATA
// =====================================================

// Data identitas yang ditampilkan sebagai kartu
const identitas = [
    { label: "NIM", isi: "1482500061" },
    { label: "Nama", isi: "Rehan Firdaus" },
    { label: "Jurusan", isi: "Sistem dan Teknologi Informasi" },
    { label: "Kampus", isi: "Universitas 17 Agustus 1945 Surabaya" },
];

// Data matakuliah (sumber utama tabel nilai)
const matakuliah = [
    { id: 1, nama: "ALJABAR LINIER", semester: 1, nilai: "AB" },
    { id: 2, nama: "BAHASA INGGRIS", semester: 1, nilai: "A" },
    { id: 3, nama: "DASAR PEMROGRAMAN", semester: 1, nilai: "AB" },
    { id: 4, nama: "ETIKA PENGEMBANGAN TEKNOLOGI SIBER", semester: 1, nilai: "A" },
    { id: 5, nama: "KALKULUS", semester: 1, nilai: "A" },
    { id: 6, nama: "KONSEP DAN FONDASI SISTEM INFORMASI", semester: 1, nilai: "AB" },
    { id: 7, nama: "MATEMATIKA DISKRIT", semester: 1, nilai: "AB" },
    { id: 8, nama: "SISTEM OPERASI", semester: 1, nilai: "B" },
    { id: 9, nama: "ALGORITMA DAN STRUKTUR DATA", semester: 2, nilai: "AB" },
    { id: 10, nama: "ARSITEKTUR DAN ORGANISASI KOMPUTER", semester: 2, nilai: "AB" },
    { id: 11, nama: "INTERAKSI MANUSIA KOMPUTER", semester: 2, nilai: "AB" },
    { id: 12, nama: "PEMROGRAMAN BERORIENTASI OBJEK", semester: 2, nilai: "A" },
    { id: 13, nama: "SISTEM BASIS DATA", semester: 2, nilai: "AB" },
    { id: 14, nama: "STATISTIKA DAN PROBABILITAS", semester: 2, nilai: "B" },
    { id: 15, nama: "TEKNOLOGI INFORMASI DAN APLIKASI BISNIS BERKEMBANG", semester: 2, nilai: "AB" },
];

// IPK per semester
const ipkSemester = [
    { semester: 1, ipk: 3.61 },
    { semester: 2, ipk: 3.58 },
];

// Bobot nilai huruf (skala empat)
const BOBOT_NILAI = { A: 4, AB: 3.5, B: 3, BC: 2.5, C: 2, D: 1, E: 0 };

// Warna lencana Bootstrap untuk tiap nilai
const WARNA_NILAI = { A: "success", AB: "primary", B: "secondary", BC: "info", C: "warning", D: "danger", E: "dark" };

// Keadaan aplikasi saat ini
let idBerikutnya = matakuliah.length + 1; // id untuk matakuliah baru
let kataKunci = "";                       // isi kotak pencarian
let semesterDipilih = "semua";            // pilihan filter semester ("semua" atau angka)

// =====================================================
// 2. FUNCTION PENGOLAH DATA
// =====================================================

// Rata-rata bobot nilai, boleh dibatasi ke satu semester
function hitungRataRataBobot(daftar, semester) {
    let total = 0;
    let jumlah = 0;

    for (const mk of daftar) {
        if (semester === undefined || mk.semester === semester) {
            total += BOBOT_NILAI[mk.nilai];
            jumlah++;
        }
    }

    return jumlah > 0 ? total / jumlah : 0;
}

// Mencari matakuliah berdasarkan kata kunci nama dan (opsional) semester
function cariMatakuliah(daftar, kunciCari, semester) {
    const hasil = [];
    const kunci = kunciCari.toUpperCase();

    daftar.forEach((mk) => {
        const cocokNama = mk.nama.toUpperCase().includes(kunci);
        const cocokSemester = semester === undefined || mk.semester === semester;

        if (cocokNama && cocokSemester) {
            hasil.push(mk);
        }
    });

    return hasil;
}

// Menghitung jumlah matakuliah untuk setiap nilai huruf
function hitungJumlahPerNilai(daftar) {
    const jumlah = {};

    for (let i = 0; i < daftar.length; i++) {
        const nilai = daftar[i].nilai;
        jumlah[nilai] = (jumlah[nilai] || 0) + 1;
    }

    return jumlah;
}

// Menyaring matakuliah dengan bobot nilai minimal tertentu
function filterNilaiMinimal(daftar, bobotMinimal, semester) {
    return daftar.filter(
        (mk) =>
            BOBOT_NILAI[mk.nilai] >= bobotMinimal &&
            (semester === undefined || mk.semester === semester)
    );
}

// =====================================================
// 3. HASIL DI CONSOLE (Bagian 1)
// =====================================================
function tampilkanHasilConsole() {
    console.log("=== Data matakuliah ===");
    console.table(matakuliah);

    console.log("\n=== Rata-rata bobot nilai (belum memperhitungkan SKS) ===");
    console.log("Semester 1     :", hitungRataRataBobot(matakuliah, 1).toFixed(2));
    console.log("Semester 2     :", hitungRataRataBobot(matakuliah, 2).toFixed(2));
    console.log("Semua semester :", hitungRataRataBobot(matakuliah).toFixed(2));

    console.log("\n=== Jumlah matakuliah per nilai ===");
    console.log(hitungJumlahPerNilai(matakuliah));

    const hasilCari = cariMatakuliah(matakuliah, "sistem");
    console.log('\n=== Matakuliah yang mengandung kata "SISTEM" ===');
    hasilCari.forEach((mk) => {
        console.log(`- ${mk.nama} (semester ${mk.semester}, nilai ${mk.nilai})`);
    });

    console.log("\n=== Matakuliah bernilai A di semester 2 ===");
    const nilaiA = filterNilaiMinimal(matakuliah, 4, 2);
    console.log(nilaiA.length > 0 ? nilaiA.map((mk) => mk.nama) : "Tidak ada");
}

// =====================================================
// 4. TAMPILAN (DOM)
// =====================================================

// Mengamankan teks sebelum disisipkan ke HTML
function esc(teks) {
    return String(teks)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
}

// Kartu identitas, dibuat dengan template literal
function renderIdentitas() {
    const wadah = document.getElementById("daftarIdentitas");

    wadah.innerHTML = identitas
        .map(
            (item) => `
        <div class="col-12 col-sm-6 col-lg-3">
            <div class="card info-card h-100">
                <div class="card-body">
                    <p class="info-label">${esc(item.label)}</p>
                    <p class="info-value">${esc(item.isi)}</p>
                </div>
            </div>
        </div>`
        )
        .join("");
}

// Kartu IPK, dibuat dengan template literal
function renderIpk() {
    const wadah = document.getElementById("daftarIpk");

    wadah.innerHTML = ipkSemester
        .map(
            (item) => `
        <div class="col-6">
            <div class="card ipk-card">
                <div class="card-body">
                    <p class="info-label">Semester ${item.semester}</p>
                    <p class="ipk-value">${item.ipk.toFixed(2)}</p>
                </div>
            </div>
        </div>`
        )
        .join("");
}

// Daftar matakuliah yang sedang tampil (hasil pencarian dan filter semester)
function ambilDaftarTampil() {
    const semester = semesterDipilih === "semua" ? undefined : Number(semesterDipilih);
    return cariMatakuliah(matakuliah, kataKunci, semester);
}

// Tabel nilai, dibuat dari array matakuliah
function renderTabel() {
    const daftar = ambilDaftarTampil();
    const badanTabel = document.getElementById("tabelMatakuliah");

    badanTabel.innerHTML = daftar
        .map(
            (mk, urutan) => `
        <tr data-id="${mk.id}">
            <th scope="row" class="text-center">${urutan + 1}</th>
            <td>${esc(mk.nama)}</td>
            <td class="text-center">${mk.semester}</td>
            <td class="text-center"><span class="badge text-bg-${WARNA_NILAI[mk.nilai]}">${mk.nilai}</span></td>
            <td class="text-center">
                <button type="button" class="btn btn-outline-danger btn-sm"
                        data-bs-toggle="modal" data-bs-target="#hapusModal"
                        data-id="${mk.id}" data-nama="${esc(mk.nama)}">Hapus</button>
            </td>
        </tr>`
        )
        .join("");

    // Pesan kosong dan ringkasan, tampilannya diatur lewat classList
    document.getElementById("pesanKosong").classList.toggle("d-none", daftar.length > 0);
    document.getElementById("ringkasan").textContent =
        `Menampilkan ${daftar.length} dari ${matakuliah.length} matakuliah. ` +
        `Rata-rata bobot nilai: ${hitungRataRataBobot(daftar).toFixed(2)} (belum memperhitungkan SKS).`;
}

// Membuat satu elemen <option> dengan createElement
function buatOpsi(nilai, teks) {
    const opsi = document.createElement("option");
    opsi.value = nilai;
    opsi.textContent = teks;
    return opsi;
}

// Pilihan filter semester dibuat dari semester yang ada pada data
function renderOpsiSemester() {
    const pilihan = document.getElementById("filterSemester");
    const daftarSemester = [...new Set(matakuliah.map((mk) => mk.semester))].sort((a, b) => a - b);
    const pilihanSebelumnya = pilihan.value || "semua";

    pilihan.innerHTML = "";
    pilihan.appendChild(buatOpsi("semua", "Semua semester"));
    daftarSemester.forEach((semester) => {
        pilihan.appendChild(buatOpsi(String(semester), `Semester ${semester}`));
    });

    const masihAda = pilihanSebelumnya === "semua" || daftarSemester.includes(Number(pilihanSebelumnya));
    pilihan.value = masihAda ? pilihanSebelumnya : "semua";
    semesterDipilih = pilihan.value;
}

// Menyegarkan opsi semester dan tabel setelah data berubah
function segarkanTampilan() {
    renderOpsiSemester();
    renderTabel();
}

// Pesan singkat di bawah layar, memakai efek jQuery
function tampilkanNotif(pesan) {
    $("#notif").stop(true, true).text(pesan).fadeIn(200).delay(2000).fadeOut(400);
}

// =====================================================
// 5. FORM TAMBAH MATAKULIAH (validasi)
// =====================================================

// Mengembalikan objek berisi pesan galat per kolom (kosong bila semua valid)
function validasiForm(nama, semester, nilai) {
    const galat = {};
    const angkaSemester = Number(semester);

    if (nama.length < 3) {
        galat.nama = "Nama matakuliah minimal 3 karakter.";
    } else if (matakuliah.some((mk) => mk.nama === nama.toUpperCase() && mk.semester === angkaSemester)) {
        galat.nama = "Matakuliah ini sudah ada di semester tersebut.";
    }

    if (semester === "" || !Number.isInteger(angkaSemester) || angkaSemester < 1 || angkaSemester > 8) {
        galat.semester = "Semester harus berupa angka 1 sampai 8.";
    }

    if (!(nilai in BOBOT_NILAI)) {
        galat.nilai = "Pilih nilai huruf.";
    }

    return galat;
}

// Menandai kolom yang salah memakai classList (kelas is-invalid milik Bootstrap)
function tampilkanGalat(galat) {
    const kolomForm = ["Nama", "Semester", "Nilai"];

    kolomForm.forEach((kolom) => {
        const kunci = kolom.toLowerCase();
        const input = document.getElementById(`input${kolom}`);
        const pesan = document.getElementById(`err${kolom}`);
        const salah = kunci in galat;

        input.classList.toggle("is-invalid", salah);
        pesan.textContent = salah ? galat[kunci] : "";
    });
}

// =====================================================
// 6. EVENT
// =====================================================

// Event dengan addEventListener: pencarian, filter semester, dan form
function pasangEventDom() {
    const kotakCari = document.getElementById("cariMatakuliah");
    const pilihSemester = document.getElementById("filterSemester");
    const formTambah = document.getElementById("formTambah");

    // Event 1: pencarian nama matakuliah
    kotakCari.addEventListener("input", () => {
        kataKunci = kotakCari.value.trim();
        renderTabel();
    });

    // Event 2: filter semester
    pilihSemester.addEventListener("change", () => {
        semesterDipilih = pilihSemester.value;
        renderTabel();
    });

    // Event 3: kirim form tambah matakuliah
    formTambah.addEventListener("submit", (event) => {
        event.preventDefault(); // cegah halaman memuat ulang

        const nama = document.getElementById("inputNama").value.trim();
        const semester = document.getElementById("inputSemester").value.trim();
        const nilai = document.getElementById("inputNilai").value;

        const galat = validasiForm(nama, semester, nilai);
        tampilkanGalat(galat);
        if (Object.keys(galat).length > 0) {
            return; // masih ada isian yang salah
        }

        const baru = { id: idBerikutnya++, nama: nama.toUpperCase(), semester: Number(semester), nilai: nilai };
        matakuliah.push(baru);

        formTambah.reset();
        segarkanTampilan();

        // Efek jQuery: baris baru muncul perlahan dan disorot sebentar
        const barisBaru = $(`#tabelMatakuliah tr[data-id="${baru.id}"]`);
        barisBaru.addClass("baris-baru").hide().fadeIn(500);
        setTimeout(() => barisBaru.removeClass("baris-baru"), 2500);

        tampilkanNotif(`"${baru.nama}" berhasil ditambahkan.`);
    });
}

// Event dengan jQuery: konfirmasi hapus matakuliah
function pasangEventJquery() {
    const modalHapus = document.getElementById("hapusModal");
    let idHapus = null;

    // Modal dibuka dari tombol Hapus pada baris tertentu
    modalHapus.addEventListener("show.bs.modal", (event) => {
        const tombol = event.relatedTarget;
        idHapus = Number(tombol.dataset.id);
        document.getElementById("namaHapus").textContent = tombol.dataset.nama;
    });

    // Event 4 (jQuery): klik "Ya, hapus"
    $("#konfirmasiHapus").on("click", function () {
        bootstrap.Modal.getInstance(modalHapus).hide();

        const baris = $(`#tabelMatakuliah tr[data-id="${idHapus}"]`);
        const namaHapus = baris.find("td").first().text();

        // Efek jQuery: baris menghilang dulu, baru datanya dihapus dari array
        baris.fadeOut(300, function () {
            const posisi = matakuliah.findIndex((mk) => mk.id === idHapus);
            if (posisi !== -1) {
                matakuliah.splice(posisi, 1);
            }
            segarkanTampilan();
            tampilkanNotif(`"${namaHapus}" dihapus.`);
        });
    });
}

// =====================================================
// 7. MENJALANKAN
// =====================================================
function mulaiAplikasi() {
    // Di Flask, tiap halaman hanya memuat sebagian elemen, jadi setiap bagian dicek dulu
    if (document.getElementById("daftarIdentitas")) {
        renderIdentitas();
    }

    if (document.getElementById("tabelMatakuliah")) {
        renderIpk();
        segarkanTampilan();
        pasangEventDom();
        pasangEventJquery();
    }
}

tampilkanHasilConsole();

// Bagian DOM hanya jalan di browser, supaya file ini tetap bisa dijalankan dengan node
if (typeof document !== "undefined") {
    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", mulaiAplikasi);
    } else {
        mulaiAplikasi();
    }
}
