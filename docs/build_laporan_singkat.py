"""Generator laporan ringkas M10 (1-2 halaman) untuk proyek SmartKasir."""

import os
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(OUT_DIR, "Laporan_Singkat_M10_SmartKasir.docx")

NAVY = RGBColor(0x1E, 0x3A, 0x8A)
GREY = RGBColor(0x66, 0x66, 0x66)


def set_cell_bg(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def judul(doc, text, size=14, space_after=4):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(space_after)


def sub(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.size = Pt(10.5)
    p.paragraph_format.space_after = Pt(10)


def heading(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = NAVY
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)


def par(doc, text, size=10.5, space_after=4):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.size = Pt(size)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(text, style="List Bullet")
    p.paragraph_format.space_after = Pt(1)
    for r in p.runs:
        r.font.size = Pt(10.5)


def placeholder(doc, caption):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    cell = t.cell(0, 0)
    set_cell_bg(cell, "F2F2F2")
    cell.width = Cm(16)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(70)
    p.paragraph_format.space_after = Pt(70)
    r = p.add_run("[ TEMPELKAN SCREENSHOT DI SINI ]")
    r.bold = True
    r.font.size = Pt(9)
    r.font.color.rgb = GREY

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = cap.add_run(caption)
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = GREY
    cap.paragraph_format.space_after = Pt(8)


def identitas(doc):
    t = doc.add_table(rows=0, cols=4)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    data = [
        ("Nama Lengkap", "............................", "Kelas", "............"),
        ("NIM", "............................", "URL GitHub", "............"),
    ]
    for left_key, left_val, right_key, right_val in data:
        cells = t.add_row().cells
        for i, (txt, bold, width) in enumerate([
            (left_key, True, 3.2), (left_val, False, 4.8),
            (right_key, True, 3.0), (right_val, False, 5.0),
        ]):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(txt)
            r.bold = bold
            r.font.size = Pt(10)
            cells[i].width = Cm(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def build():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10.5)

    sec = doc.sections[0]
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(1.8)

    judul(doc, "LAPORAN PRAKTIKUM MINGGU 10", size=15)
    sub(doc, "Aplikasi SmartKasir — Mobile Programming\n"
             "D4 Bisnis Digital, Politeknik Negeri Banjarmasin | Semester Ganjil 2026/2027")

    identitas(doc)

    heading(doc, "1. Deskripsi Singkat Aplikasi")
    par(doc,
        "SmartKasir adalah aplikasi kasir (Point of Sale) digital berbasis Flutter yang dibangun pada "
        "praktikum minggu 10. Aplikasi ini menampilkan katalog produk toko lengkap dengan harga berformat "
        "Rupiah, indikator status stok otomatis, filter kategori cepat, dan navigasi bawah empat menu "
        "operasional. Proyek dibuat melalui perintah flutter create smartkasir_app di folder C:\\Flutter, "
        "dengan empat pustaka pendukung: sqflite, path, shared_preferences, dan intl. Seluruh kode "
        "diverifikasi melalui flutter analyze (tanpa kesalahan), flutter test (lulus), dan dijalankan "
        "langsung pada Google Chrome menggunakan Hot Reload dari Toolbar Run IDE.")

    heading(doc, "2. Fitur yang Diimplementasikan")
    par(doc, "Aplikasi dibangun secara modular ke dalam tiga halaman utama:", space_after=2)
    bullet(doc, "Splash Screen — menampilkan logo, nama aplikasi, slogan, dan indikator loading "
                "dengan hitung mundur otomatis 10 detik (hasil Live Tweak 2) sebelum berpindah ke beranda "
                "menggunakan Navigator.pushReplacement.")
    bullet(doc, "Dashboard Beranda — memuat banner ringkasan omzet harian dalam format Rupiah, deretan "
                "FilterChip kategori (Semua, Makanan, Minuman, Snack) yang menyaring katalog secara dinamis, "
                "serta GridView dua kolom berisi foto, nama, harga, dan tombol tambah produk.")
    bullet(doc, "Indikator Stok & Promo — badge status stok dinamis dengan logika percabangan: hijau untuk "
                "stok aman (> 5 unit), kuning untuk stok menipis (≤ 5 unit), dan merah untuk stok habis. "
                "Tombol tambah otomatis nonaktif ketika stok nol, serta label merah PROMO n% hanya muncul "
                "pada produk yang memiliki nilai diskon.")
    bullet(doc, "Navigasi Bawah — BottomNavigationBar bertipe fixed dengan empat tab menu operasional: "
                "Beranda, Kasir, Riwayat, dan Toko.")

    heading(doc, "3. Penerapan Live Tweak")
    par(doc, "Ketiga tantangan modifikasi kode mandiri telah diterapkan dan diuji melalui Hot Reload:", space_after=2)
    bullet(doc, "Mengubah tema warna Material 3: seedColor pada lib/main.dart diubah dari biru navy "
                "menjadi Colors.teal sehingga seluruh aksen antarmuka beradaptasi.")
    bullet(doc, "Mengubah durasi Splash Screen: nilai _durasiDetik diubah dari 5 menjadi 10 detik dengan "
                "teks keterangan 'Menyiapkan sistem SmartKasir (...)'.")
    bullet(doc, "Menambahkan badge promo diskon: produk Kopi Susu Gula Aren (id 1) diberi atribut "
                "diskonPersen: 20 sehingga kartunya menampilkan label PROMO 20%.")

    heading(doc, "4. Bukti Tampilan (Screenshot)")
    placeholder(doc, "Gambar 1. Splash Screen dengan hitung mundur 10 detik.")
    placeholder(doc, "Gambar 2. Dashboard Beranda: tema teal, banner omzet, dan badge PROMO 20% pada produk Kopi Susu Gula Aren.")
    placeholder(doc, "Gambar 3. Navigasi bawah empat tab menu (Beranda, Kasir, Riwayat, Toko).")
    placeholder(doc, "Gambar 4. Riwayat komit pada GitHub Desktop (bukti unggah repositori).")

    heading(doc, "5. Kesimpulan")
    par(doc,
        "Praktikum minggu 10 telah berhasil diselesaikan. Aplikasi SmartKasir terbangun dengan arsitektur "
        "modular yang memisahkan model data, halaman, dan konfigurasi tema, serta seluruh fitur wajib — "
        "splash screen bertimer, dashboard katalog berformat Rupiah dengan badge stok dan promo, dan "
        "navigasi bawah empat menu — berjalan baik pada Google Chrome. Ketiga tantangan Live Tweak juga "
        "telah diterapkan tanpa kesalahan kompilasi, dan kode proyek siap dipublikasikan melalui GitHub Desktop.")

    doc.save(OUT_FILE)
    print("OK ->", OUT_FILE)


if __name__ == "__main__":
    build()