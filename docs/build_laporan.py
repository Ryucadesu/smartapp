"""Generator laporan praktikum M10 (format .docx) untuk proyek SmartKasir."""

import os
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(OUT_DIR, "Laporan_Praktikum_M10_SmartKasir.docx")

NAVY = RGBColor(0x1E, 0x3A, 0x8A)
GREY = RGBColor(0x66, 0x66, 0x66)

# Identitas mahasiswa - silakan isi sebelum dikumpulkan
IDENTITAS = [
    ("Nama Lengkap", "............................................."),
    ("NIM", "............................................."),
    ("Kelas", "............................................."),
    ("URL Repositori GitHub Individu", "https://github.com/username/smartkasir_app"),
]


def set_cell_bg(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def style_base_font(doc):
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")


def heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = NAVY
        run.font.name = "Calibri"
    return h


def para(doc, text, bold=False, italic=False, size=None, align=None, color=None, space_after=6):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    if size:
        run.font.size = Pt(size)
    if color:
        run.font.color.rgb = color
    if align:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    return p


def bullet(doc, items):
    for item in items:
        p = doc.add_paragraph(item, style="List Bullet")
        p.paragraph_format.space_after = Pt(2)


def numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(item, style="List Number")
        p.paragraph_format.space_after = Pt(2)


def placeholder_gambar(doc, caption, tinggi_cm=7.5):
    """Membuat kotak placeholder abu-abu tempat menempelkan screenshot."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    cell = table.cell(0, 0)
    set_cell_bg(cell, "F2F2F2")
    cell.width = Cm(15)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(tinggi_cm * 28.35 / 2.5)
    p.paragraph_format.space_after = Pt(tinggi_cm * 28.35 / 2.5)
    run = p.add_run("[ TEMPELKAN SCREENSHOT DI SINI ]")
    run.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = GREY

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = cap.add_run(caption)
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = GREY
    cap.paragraph_format.space_after = Pt(10)


def tabel(doc, header, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(header):
        hdr[i].text = ""
        run = hdr[i].paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_bg(hdr[i], "1E3A8A")

    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(val))
            run.font.size = Pt(10)

    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t


def build():
    doc = Document()
    style_base_font(doc)

    sec = doc.sections[0]
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.5)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.0)

    # ============================== COVER ==============================
    doc.add_paragraph().paragraph_format.space_after = Pt(30)
    para(doc, "LAPORAN PRAKTIKUM MINGGU 10", bold=True, size=20,
         align=WD_ALIGN_PARAGRAPH.CENTER, color=NAVY, space_after=4)
    para(doc, "Pembuatan Proyek Flutter, Setup Library, Versioning GitHub Desktop,",
         size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    para(doc, "Splash Screen, & Dashboard Katalog",
         size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=18)

    para(doc, "APLIKASI SMARTKASIR", bold=True, size=16,
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)

    placeholder_gambar(doc, "Gambar 0. Logo / Tampilan Splash Screen SmartKasir", tinggi_cm=6)

    para(doc, "Mata Kuliah: Mobile Programming", bold=True,
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    para(doc, "Program Studi Sarjana Terapan (D4) Bisnis Digital",
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    para(doc, "Jurusan Administrasi Bisnis",
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    para(doc, "Politeknik Negeri Banjarmasin (Poliban)",
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    para(doc, "Tahun Akademik Semester Ganjil 2026/2027",
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    para(doc, "Dosen Pengampu: Ronny Faslah, M.Kom.",
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)

    doc.add_page_break()

    # ============================== IDENTITAS ==============================
    heading(doc, "Identitas Mahasiswa")
    tabel(doc, ["Keterangan", "Isi"], IDENTITAS, widths=[6, 10])

    # ============================== A. TUJUAN ==============================
    heading(doc, "A. Tujuan Praktikum")
    para(doc, "Mahasiswa mampu:")
    numbered(doc, [
        "Membuat proyek Flutter baru bernama smartkasir_app melalui menu terminal IDE.",
        "Mengelola struktur direktori proyek Flutter di dalam workspace IDE.",
        "Menambahkan dependensi pustaka bisnis (sqflite, path, shared_preferences, intl) serta menangani izin Developer Mode (Symlink) pada Windows.",
        "Mempublikasikan repositori proyek ke GitHub melalui GitHub Desktop secara visual.",
        "Menjalankan aplikasi ke Google Chrome (Early Launch) sejak awal.",
        "Memanfaatkan Hot Reload (tombol Petir) dan Hot Restart (tombol Panah Melingkar) pada Toolbar Run IDE.",
        "Membangun halaman antarmuka bisnis secara modular: Dashboard Beranda, Navigasi Bawah, dan Splash Screen.",
        "Menyelesaikan 3 tantangan modifikasi kode mandiri (Live Tweak).",
    ])

    # ============================== B. SPESIFIKASI ==============================
    heading(doc, "B. Spesifikasi Lingkungan Pengembangan")
    tabel(doc, ["Komponen", "Keterangan"], [
        ("Framework", "Flutter 3.38.9 (stable), Dart 3.10.8"),
        ("IDE", "Visual Studio Code"),
        ("Target Platform", "Google Chrome (web-javascript)"),
        ("Version Control", "Git 2.53.0 + GitHub Desktop (GUI)"),
        ("Sistem Operasi", "Windows"),
        ("Lokasi Proyek", "C:\\Flutter\\smartkasir_app"),
    ], widths=[5, 11])

    heading(doc, "Dependencies (pubspec.yaml)", level=2)
    tabel(doc, ["Pustaka", "Versi", "Fungsi"], [
        ("sqflite", "2.4.2+1", "Basis data SQLite lokal (persiapan Minggu 11)"),
        ("path", "1.9.1", "Manajemen path direktori basis data"),
        ("shared_preferences", "2.5.5", "Penyimpanan preferensi/pengaturan aplikasi"),
        ("intl", "0.20.3", "Format angka & mata uang Rupiah (id_ID)"),
    ], widths=[4, 3, 9])

    # ============================== C. STRUKTUR ==============================
    heading(doc, "C. Struktur Proyek")
    para(doc, "Struktur folder inti aplikasi SmartKasir adalah sebagai berikut:")
    tabel(doc, ["Berkas / Folder", "Deskripsi"], [
        ("lib/main.dart", "Entry point aplikasi, konfigurasi tema Material 3, dan routing awal ke Splash Screen"),
        ("lib/models/produk.dart", "Blueprint class Produk dan koleksi data dummy 6 produk"),
        ("lib/pages/splash_screen_page.dart", "Layar pembuka dengan countdown timer otomatis"),
        ("lib/pages/main_navigation_page.dart", "Kerangka navigasi bawah 4 tab menu operasional"),
        ("lib/pages/dashboard_page.dart", "Halaman beranda: banner omzet, filter chip, grid katalog produk"),
        ("test/widget_test.dart", "Smoke test memastikan Splash Screen tampil"),
        ("pubspec.yaml", "Daftar dependensi pustaka proyek"),
    ], widths=[6, 10])

    placeholder_gambar(doc, "Gambar 1. Struktur folder proyek pada panel Explorer IDE", tinggi_cm=6)

    # ============================== D. LANGKAH ==============================
    heading(doc, "D. Langkah Pengerjaan")
    heading(doc, "1. Pembuatan Proyek Flutter", level=2)
    para(doc, "Proyek dibuat melalui terminal IDE pada folder induk C:\\Flutter dengan perintah:")
    para(doc, "flutter create smartkasir_app", bold=True, size=10)

    heading(doc, "2. Instalasi Dependensi", level=2)
    para(doc, "Pustaka pendukung ditambahkan sekaligus melalui terminal:")
    para(doc, "flutter pub add sqflite path shared_preferences intl", bold=True, size=10)

    heading(doc, "3. Setup Versioning GitHub Desktop", level=2)
    items_gh = [
        "Menambahkan repository lokal melalui menu File → Add Local Repository.",
        "Memilih folder proyek C:\\Flutter\\smartkasir_app lalu klik Add Repository.",
        "Klik tombol Publish repository, menghilangkan tanda centang \"Keep this code private\".",
        "Menambahkan seluruh anggota kelompok sebagai Collaborators (untuk proyek kelompok).",
    ]
    for i, item in enumerate(items_gh, start=1):
        p = doc.add_paragraph(f"{i}. {item}")
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.space_after = Pt(2)

    heading(doc, "4. Early Launch ke Google Chrome", level=2)
    paralist = doc.add_paragraph()
    paralist.add_run("Target perangkat diatur ke ").font.size = Pt(11)
    r = paralist.add_run("Chrome (web-javascript)")
    r.bold = True
    paralist.add_run(", lalu aplikasi dijalankan melalui menu Run → Run Without Debugging (Ctrl + F5).")

    # ============================== E. FITUR ==============================
    heading(doc, "E. Fitur Aplikasi yang Dibangun")
    tabel(doc, ["No", "Fitur", "Berkas", "Keterangan"], [
        ("1", "Splash Screen + Timer Countdown", "splash_screen_page.dart",
         "Menampilkan logo, nama aplikasi, slogan, dan indikator loading. Hitung mundur otomatis lalu berpindah ke beranda menggunakan Navigator.pushReplacement."),
        ("2", "Banner Ringkasan Omzet", "dashboard_page.dart",
         "Kartu gradasi biru navy berisi total penjualan hari ini terformat Rupiah dan badge jumlah transaksi."),
        ("3", "Filter Kategori Cepat", "dashboard_page.dart",
         "Deretan FilterChip horizontal (Semua, Makanan, Minuman, Snack) yang menyaring katalog secara dinamis via setState."),
        ("4", "Grid Katalog Produk 2 Kolom", "dashboard_page.dart",
         "GridView.builder dengan childAspectRatio 0.90 menampilkan kartu produk berisi foto, nama, harga, dan tombol tambah."),
        ("5", "Badge Status Stok Dinamis", "dashboard_page.dart",
         "Logika if-else: Hijau (> 5 unit), Kuning (<= 5 unit), Merah (Habis)."),
        ("6", "Badge Promo Diskon", "dashboard_page.dart",
         "Label merah PROMO n% hanya dirender jika atribut diskonPersen > 0."),
        ("7", "Format Mata Uang Rupiah", "dashboard_page.dart",
         "Fungsi _formatRupiah menggunakan NumberFormat.currency locale id_ID."),
        ("8", "Proteksi Tombol Kasir", "dashboard_page.dart",
         "Tombol tambah (+) dinonaktifkan (onTap null) dan berwarna abu-abu bila stok produk 0."),
        ("9", "Navigasi Bawah 4 Menu", "main_navigation_page.dart",
         "BottomNavigationBar type fixed: Beranda, Kasir, Riwayat, Toko dengan ikon aktif/pasif berbeda."),
    ], widths=[1.2, 4, 4, 6.8])

    # ============================== F. LIVE TWEAK ==============================
    heading(doc, "F. Penerapan 3 Tantangan Live Tweak")
    tabel(doc, ["No", "Tantangan", "Berkas", "Perubahan", "Hasil"], [
        ("1", "Mengubah Tema Warna Material 3", "lib/main.dart",
         "seedColor diubah dari Color(0xFF1E3A8A) menjadi Colors.teal",
         "Seluruh warna aksen tombol, chip, dan banner beradaptasi menjadi palet teal"),
        ("2", "Mengubah Durasi Splash Screen", "lib/pages/splash_screen_page.dart",
         "_durasiDetik diubah dari 5 menjadi 10 dan teks menjadi 'Menyiapkan sistem SmartKasir (...)'",
         "Splash Screen tampil 10 detik penuh sebelum berpindah ke dashboard"),
        ("3", "Menambahkan Badge Promo Diskon", "lib/models/produk.dart",
         "Produk id 1 (Kopi Susu Gula Aren) ditambahkan diskonPersen: 20",
         "Kartu produk menampilkan label merah 'PROMO 20%'"),
    ], widths=[1, 3.3, 3.5, 4.6, 3.6])

    # ============================== G. BUKTI ==============================
    heading(doc, "G. Bukti Tampilan Aplikasi")
    placeholder_gambar(doc, "Gambar 2. Splash Screen dengan hitung mundur 10 detik (Tema Biru Navy)", tinggi_cm=7)
    placeholder_gambar(doc, "Gambar 3. Dashboard Beranda dengan tema warna baru (Teal) dan badge PROMO 20% pada produk Kopi Susu Gula Aren", tinggi_cm=7)
    placeholder_gambar(doc, "Gambar 4. Tampilan filter kategori (mis. kategori Makanan) dan badge status stok", tinggi_cm=7)
    placeholder_gambar(doc, "Gambar 5. Navigasi bawah 4 tab menu: Beranda, Kasir, Riwayat, Toko", tinggi_cm=7)

    # ============================== H. PENGUJIAN ==============================
    heading(doc, "H. Hasil Pengujian")
    tabel(doc, ["Pengujian", "Perintah / Aksi", "Hasil"], [
        ("Analisis kode statis", "flutter analyze", "No issues found"),
        ("Smoke test", "flutter test", "All tests passed"),
        ("Build web", "flutter build web", "Built build\\web"),
        ("Hot Reload", "Klik tombol Petir pada Toolbar Run", "Perubahan UI tampil < 1 detik"),
        ("Hot Restart", "Klik tombol Panah Melingkar", "Splash Screen restart dari detik ke-10"),
        ("Filter kategori", "Klik chip Makanan/Minuman/Snack", "Katalog tersaring sesuai kategori"),
        ("Proteksi stok", "Amati produk Matcha Latte Ice (stok 0)", "Tombol tambah nonaktif & badge merah"),
    ], widths=[4, 6, 6])

    # ============================== I. KESIMPULAN ==============================
    heading(doc, "I. Kesimpulan")
    para(doc,
         "Aplikasi SmartKasir berhasil dibangun menggunakan Flutter dengan arsitektur modular yang "
         "memisahkan model data, halaman, dan konfigurasi tema. Seluruh fitur utama pada panduan "
         "praktikum minggu 10 — Splash Screen dengan timer, Dashboard katalog berformat Rupiah dengan "
         "badge stok dinamis, serta navigasi bawah 4 menu — telah diimplementasikan dan diuji melalui "
         "Hot Reload pada Google Chrome. Ketiga tantangan Live Tweak berhasil diterapkan sehingga "
         "aplikasi menampilkan tema teal, durasi splash 10 detik, dan badge PROMO 20%. Proyek juga "
         "telah disiapkan untuk version control dan publikasi melalui GitHub Desktop.")

    # ============================== LAMPIRAN ==============================
    doc.add_page_break()
    heading(doc, "Lampiran: Bukti GitHub Desktop")
    para(doc, "Sertakan tangkapan layar jendela GitHub Desktop yang menampilkan riwayat komit berhasil diunggah.")
    placeholder_gambar(doc, "Gambar 6. Riwayat komit dan status push pada GitHub Desktop", tinggi_cm=8)

    tabel(doc, ["Keterangan", "Isi"], [
        ("Judul Komit", "feat(m10): splash screen, bottom nav dashboard, dan katalog produk"),
        ("Deskripsi Komit", "Menyelesaikan praktikum minggu 10 dan 3 tantangan live tweak"),
        ("Status", "Successfully pushed to origin/main"),
    ], widths=[4.5, 11.5])

    doc.save(OUT_FILE)
    print("OK ->", OUT_FILE)


if __name__ == "__main__":
    build()