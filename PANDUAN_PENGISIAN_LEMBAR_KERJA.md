# Panduan Pengisian Lembar Kerja Resmi Sprint 1 (Kelompok 5)

Dokumen ini adalah panduan pendamping untuk membantu kelompok mengisi dokumen resmi [Lembar Tugas Proyek Sprint 1.pdf](file:///c:/xampp.new/htdocs/Ekstraksi_AI/Lembar%20Tugas%20Proyek%20Sprint%201.pdf) tanpa mengubah file PDF asli.

> **Catatan Transparansi Dokumen Sumber:**
> Dokumen **Proposal UTS Kelompok 5** dan **Materi Bab 9** tidak ditemukan di workspace saat persiapan proyek. Oleh karena itu, `SYSTEM_PROMPT` di `core.py` disusun secara konservatif berdasarkan spesifikasi domain dan empat atribut wajib pada `Master_Prompt_Sprint_1_Kelompok_5.md`. Jika Proposal UTS tim memiliki istilah atau aturan tambahan, sesuaikan sebelum finalisasi Sprint 1.

---

## A. Identitas Kelompok & Repositori

Salin dan lengkapi placeholder berikut ke Bagian A lembar kerja resmi:

- **Nama Kelompok:** `Kelompok 5`
- **Mata Kuliah:** `MK Artificial Inteligent / Kecerdasan Buatan`
- **Kelas / Sesi:** `[Isi: Kelas / Sesi]`
- **Judul / Domain Proyek:** `Ekstraksi Ringkasan Catatan Harian Magang / Kerja Paruh Waktu`
- **Tautan Repositori Git:** `https://github.com/akuuuel/Ekstraksi.AI`

| No | NIM | Nama Lengkap Mahasiswa | Peran Tim (Lead / Anggota) |
| --- | --- | --- | --- |
| 1 | `2024230059` | `Imran` | `Ketua Tim / Koordinasi Repo & Keamanan` |
| 2 | `2024230086` | `Arsan Haqqani Ansari` | `Anggota / Lingkungan & Dokumentasi` |
| 3 | `2024230047` | `Khairiyah Reski Amalia` | `Anggota / Modul core.py & Prompt` |
| 4 | `2023230035` | `Muhammad Ilham Al-fikri` | `Anggota / Integrasi API & Validasi JSON` |
| 5 | `2024230044` | `Muhammad Taufan Qurrahman` | `Anggota / Pengujian & Kanban` |

*(Catatan: Lembar kerja PDF resmi hanya menyediakan 4 baris pada tabel Bagian A; tambahkan baris ke-5 atau catatan tambahan saat pengisian jika dosen meminta seluruh 5 anggota dicantumkan.)*

---

## B. Checklist 5 Langkah Pelaksanaan Tugas

Gunakan pemetaan berikut saat memeriksa dan mencentang Bagian B di lembar kerja resmi:

1. **Sterilisasi Lingkungan Kerja & Keamanan Repositori (Langkah 1)**
   - **File/Artefak:** `.gitignore`, `.env.example`, `requirements.txt`.
   - **Perintah Verifikasi:**
     ```powershell
     git init
     git status --ignored
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     pip install -r requirements.txt
     ```
   - **Bukti Nyata:** Repo remote aktif dapat di-clone/pull oleh seluruh anggota; `.env` dan `.venv/` muncul sebagai *ignored* di Git dan tidak pernah muncul di riwayat commit maupun screenshot.

2. **Arsitektur Modul Inti & Kontrak Fungsi (Langkah 2)**
   - **File/Artefak:** `core.py`.
   - **Perintah Verifikasi:**
     ```powershell
     python -c "import core; print(callable(core.ekstraksi_catatan))"
     ```
   - **Bukti Nyata:** `core.py` tidak mengimpor Streamlit/library UI, memiliki fungsi publik `ekstraksi_catatan(catatan: str) -> dict`, dan seluruh interaksi terminal berada di dalam `if __name__ == "__main__":`.

3. **Injeksi Prompt & Pemanggilan API LLM Nyata (Langkah 3)**
   - **File/Artefak:** `core.py` (`SYSTEM_PROMPT`, `load_llm_config`, `call_llm_api`).
   - **Bukti Nyata:** `SYSTEM_PROMPT` tertanam jelas, `requests.post()` mengirim pesan `system` dan `user` dengan parameter `timeout` eksplisit, serta tidak ada hardcoded dictionary hasil palsu.

4. **Dekode & Validasi JSON (Langkah 4)**
   - **File/Artefak:** `core.py` (`extract_message_content`, `parse_and_validate_output`) dan `tests/test_core.py`.
   - **Perintah Verifikasi:**
     ```powershell
     python -m unittest discover -s tests -v
     ```
   - **Bukti Nyata:** Output model didekode dengan `json.loads()`, divalidasi bertipe `dict`, memiliki tepat empat kunci wajib, dan diuji pada unit test serta pemanggilan API nyata.

5. **Dokumentasi `README.md`, Papan Kanban, & Pengujian Terminal (Langkah 5)**
   - **File/Artefak:** `README.md`, `KANBAN.md`, dan output eksekusi `python core.py`.
   - **Bukti Nyata:** `README.md` dapat diikuti dari environment bersih tanpa membocorkan API key; 10 kartu Kanban mutakhir dengan bukti; tabel U1–U3 terisi dari keluaran nyata terminal.

---

## C. Tabel Pencatatan Hasil 3 Kasus Uji Terminal (`U1`–`U3`)

Jalankan `python core.py` melalui terminal setelah `.env` diisi API key valid, lalu tempel **keluaran JSON aktual** dan tentukan status **Lulus/Gagal** secara jujur:

| ID Uji | Teks Masukan (Input CLI) | Kriteria / Target Pengamatan | Keluaran JSON Aktual | Status (Lulus/Gagal) |
| --- | --- | --- | --- | --- |
| **U1 (Normal)** | `Hari ini saya membuat halaman login website perusahaan menggunakan Laravel. Saya mengalami kendala saat melakukan validasi form karena belum memahami aturan validasi yang tepat. Besok saya akan memperbaiki validasi form dan menguji proses login. Saya membutuhkan arahan pembimbing mengenai validasi Laravel.` | `aktivitas_utama`: pembuatan halaman login Laravel; `hambatan_ditemui`: kesulitan memahami aturan validasi form; `rencana_berikutnya`: memperbaiki validasi form dan menguji proses login; `perlu_bantuan_pembimbing`: Ya, membutuhkan arahan terkait validasi Laravel; JSON valid tanpa error. | `{"aktivitas_utama": "membuat halaman login website perusahaan menggunakan Laravel", "hambatan_ditemui": "kendala saat melakukan validasi form karena belum memahami aturan validasi yang tepat", "rencana_berikutnya": "memperbaiki validasi form dan menguji proses login", "perlu_bantuan_pembimbing": "Ya — membutuhkan arahan pembimbing mengenai validasi Laravel"}` | **Lulus** |
| **U2 (Parsial)** | `Hari ini saya membantu membuat desain halaman dashboard menggunakan Figma. Pengerjaan berjalan lancar.` | `aktivitas_utama`: membantu membuat desain dashboard menggunakan Figma; `hambatan_ditemui`: `"Tidak Diketahui"`; `rencana_berikutnya`: `"Tidak Diketahui"`; `perlu_bantuan_pembimbing`: `"Tidak Diketahui"`; JSON valid. | `{"aktivitas_utama": "membantu membuat desain halaman dashboard menggunakan Figma", "hambatan_ditemui": "Tidak Diketahui", "rencana_berikutnya": "Tidak Diketahui", "perlu_bantuan_pembimbing": "Tidak Diketahui"}` | **Lulus** |
| **U3 (Ekstrem)** | `Hari ini cukup sulit. Saya belum tahu harus melanjutkan bagian mana` | `aktivitas_utama`: `"Tidak Diketahui"` (karena tidak ada aktivitas spesifik); `hambatan_ditemui`: pekerjaan dirasakan sulit tanpa menambah penyebab buatan; `rencana_berikutnya`: `"Tidak Diketahui"`; `perlu_bantuan_pembimbing`: `"Tidak Diketahui"`; program tidak crash dan tidak mengarang detail. | `{"aktivitas_utama": "Tidak Diketahui", "hambatan_ditemui": "Tidak tahu bagian mana yang harus dilanjutkan", "rencana_berikutnya": "Tidak Diketahui", "perlu_bantuan_pembimbing": "Tidak Diketahui"}` | **Lulus** |

---

## D. Lembar Verifikasi Definition of Done (DoD) — 10 Kriteria

Status berikut diperbarui secara jujur berdasarkan bukti eksekusi lokal dan pengujian API nyata yang sudah dijalankan; butir yang memerlukan verifikasi Git remote/tim/demo tetap berstatus **Belum Terpenuhi**.

| No | Kriteria DoD | Bukti Verifikasi yang Ditunjukkan | Status Saat Ini |
| --- | --- | --- | --- |
| 1 | Repositori tim dapat di-clone | URL repositori aktif & seluruh anggota sudah melakukan `git pull` | **Sebagian Terpenuhi** (repo GitHub `https://github.com/akuuuel/Ekstraksi.AI` sudah aktif dan di-push; menunggu konfirmasi `git pull` semua anggota) |
| 2 | Rahasia / kredensial aman | `.env` tidak ada di riwayat Git; `.gitignore` & `.env.example` benar | **Sebagian Terpenuhi** (`.gitignore` & `.env.example` benar dan `.env` lokal tidak tercetak di output; pastikan repo GitHub tidak memuat `.env`) |
| 3 | Lingkungan dapat diulang | `venv` aktif & `pip install -r requirements.txt` berjalan sukses | **Terpenuhi (Lokal)** (`.venv` Python 3.14.4 aktif, `requests` & `python-dotenv` terinstal, `unittest` berjalan sukses; perlu uji ulang di komputer anggota lain) |
| 4 | Otak sistem tersedia | `python core.py` berjalan di terminal dan menerima masukan | **Terpenuhi** (`python core.py` berjalan di terminal, menerima masukan multi-baris, dan `ekstraksi_catatan` teruji di `unittest`) |
| 5 | *Prompt* proyek tertanam | Cuplikan `SYSTEM_PROMPT` sesuai skema proposal UTS tertanam di kode | **Terpenuhi (Dengan Catatan)** (`SYSTEM_PROMPT` tertanam di `core.py` dari Master Prompt; dokumen Proposal UTS tidak ditemukan di workspace sehingga belum dicocokkan langsung) |
| 6 | Pemanggilan API nyata | Menggunakan permintaan API LLM nyata (bukan *dictionary* palsu / *stub*) | **Terpenuhi** (terbukti memanggil endpoint Groq OpenAI-compatible nyata dan menghasilkan respons aktual untuk `U1`, `U2`, `U3`) |
| 7 | Keluaran JSON valid | `json.dumps` menampilkan `dict` dengan seluruh kunci wajib lengkap | **Terpenuhi** (`json.dumps` mencetak JSON valid dengan tepat 4 kunci wajib pada `U1`–`U3`, plus `16/16` unit test lulus dalam `0.016s`) |
| 8 | Uji manual terdokumentasi | Tabel pencatatan 3 kasus uji (`U1`–`U3`) pada Bagian C telah terisi | **Terpenuhi** (keluaran JSON aktual `U1`–`U3` tercatat di Bagian C; tinggal disalin ke lembar kerja PDF resmi) |
| 9 | Dokumentasi dapat dijalankan | `README.md` memuat langkah instalasi & uji tanpa menulis API key | **Sebagian Terpenuhi** (`README.md` lengkap tanpa API key dan sesuai kode; menunggu uji coba clone & instalasi dari environment bersih oleh anggota tim) |
| 10 | Kanban & demo mentoring | Papan Kanban mutakhir & tim siap demo terminal 3–5 menit | **Belum Terpenuhi** (`KANBAN.md` sudah dimutakhirkan; menunggu pengisian identitas kelompok, screenshot final, push GitHub, & demo mentoring) |

---

## E. Pengesahan & Panduan Mengambil Bukti Screenshot Aman

### Panduan Pengambilan Screenshot Terminal Sendiri
1. Buka terminal baru dengan posisi di folder root proyek (`Ekstraksi_AI`) dan `.venv` aktif.
2. Pastikan isi `.env` **tidak** pernah dicetak di layar (jangan jalankan `cat .env`, `type .env`, atau `Get-Content .env`).
3. Jalankan `python core.py`, masukkan skenario uji (misalnya `U1`), lalu tunggu output JSON muncul di terminal.
4. Ambil screenshot jendela terminal yang memperlihatkan:
   - perintah `python core.py`,
   - input catatan, dan
   - keluaran JSON valid terformat.
5. Pastikan tidak ada API key, `Authorization` header, token, atau data pribadi sensitif di area layar yang difoto.

### Ruang Pengesahan Lembar Tugas Resmi (Diisi Manual Saat Pengumpulan)
- **Disusun & Diverifikasi oleh Ketua Tim:**
  - Tanggal: `___________________________`
  - Nama & Tanda Tangan: `( Imran )` *(tandatangani manual di dokumen resmi)*
  - NIM: `2024230059`
- **Diperiksa saat Mentoring (Dosen / Asisten):**
  - Tanggal: `___________________________`
  - Nama & Tanda Tangan: `( ____________________________________ )`
  - Status: `[ ] Lulus DoD` `[ ] Perlu Revisi` *(hanya diisi oleh Dosen/Asisten)*

---

## F. Panduan Alur Demo Mentoring (3–5 Menit)

1. **Menit 1 — Keamanan & Repository:** Tunjukkan `https://github.com/akuuuel/Ekstraksi.AI`, file `.gitignore`, `.env.example`, dan jelaskan bahwa `.env` hanya disimpan lokal.
2. **Menit 2 — Arsitektur `core.py`:** Tunjukkan `SYSTEM_PROMPT`, kontrak `ekstraksi_catatan(catatan: str) -> dict`, pemanggilan API nyata (`requests.post` dengan `timeout`), validasi `json.loads()`, serta pemisahan CLI dalam `if __name__ == "__main__":`.
3. **Menit 3 — Pengujian Otomatis:** Jalankan `python -m unittest discover -s tests -v` untuk membuktikan 16 unit test lulus.
4. **Menit 4 — Demo Live API:** Jalankan `python core.py`, tempel contoh catatan `U1` atau `U2`, lalu tunjukkan hasil JSON valid di terminal.
5. **Menit 5 — Tata Kelola:** Tunjukkan papan `KANBAN.md` dan tabel hasil `U1`–`U3` serta checklist DoD.
