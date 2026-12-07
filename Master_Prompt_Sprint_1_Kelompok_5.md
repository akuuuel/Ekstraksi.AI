# MASTER PROMPT --- Menyelesaikan Proyek Kelompok 5, Sprint 1

> **Tujuan:** Gunakan prompt ini satu kali pada AI coding agent yang
> memiliki akses ke folder proyek/IDE dan terminal. Agent diminta
> mengerjakan implementasi secara langsung, bukan hanya memberikan
> tutorial atau contoh kode.

------------------------------------------------------------------------

## PROMPT UNTUK AI CODING AGENT

Anda bertindak sebagai **Senior Python Engineer sekaligus pendamping
teknis proyek mahasiswa**. Saya ingin Anda menyelesaikan pekerjaan
**Sprint 1: Core Logic Purwarupa** secara menyeluruh di workspace yang
sedang terbuka.

Jangan hanya menjelaskan apa yang harus dilakukan. **Periksa workspace,
buat atau perbaiki file, jalankan perintah yang diperlukan, uji kode,
perbaiki kesalahan, dan siapkan seluruh artefak pengumpulan yang memang
dapat diselesaikan dari lingkungan ini.** Kerjakan secara bertahap dan
verifikasi hasil setiap tahap.

## 1. Identitas dan konteks proyek

-   Mata kuliah: Kecerdasan Buatan Praktis (MK230).
-   Tugas: Project-Based Learning, Sprint 1 --- Core Logic Purwarupa.
-   Kelompok: Kelompok 5.
-   Domain proyek: **Ekstraksi Ringkasan Catatan Harian Magang / Kerja
    Paruh Waktu**.
-   Fokus Sprint 1: membangun otak sistem dalam `core.py`, mengelola
    rahasia/kredensial dengan aman, dan melakukan pengujian terstruktur
    langsung melalui terminal.
-   Sprint 1 **bukan** tahap membangun UI. Jangan membuat Streamlit,
    frontend, dashboard, login, database, atau fitur UI lain. UI berat
    ditunda ke Sprint 2.

### Fungsi sistem

Sistem menerima catatan harian magang atau kerja paruh waktu dalam
bentuk teks bebas, lalu menggunakan **LLM melalui pemanggilan API
nyata** untuk mengekstrak informasi ke dalam JSON dengan tepat empat
atribut wajib:

``` json
{
  "aktivitas_utama": "",
  "hambatan_ditemui": "",
  "rencana_berikutnya": "",
  "perlu_bantuan_pembimbing": ""
}
```

Nilai atribut harus berupa string. Jika informasi tidak disebutkan atau
tidak dapat disimpulkan secara aman dari catatan, isi dengan string
**`"Tidak Diketahui"`**. Jangan mengarang informasi, jangan menyimpulkan
detail yang tidak didukung catatan, dan jangan menambahkan atribut lain
ke objek hasil akhir.

Untuk `perlu_bantuan_pembimbing`, gunakan nilai yang didukung catatan: -
`"Ya"` jika catatan secara jelas menyatakan membutuhkan bantuan/arahan
pembimbing. - `"Tidak"` jika catatan secara jelas menyatakan tidak
membutuhkan bantuan atau menyatakan dapat menyelesaikan pekerjaan tanpa
bantuan. - `"Tidak Diketahui"` jika catatan tidak memberi informasi yang
cukup. - Jika diperlukan, alasan singkat boleh disertakan setelah nilai,
misalnya `"Ya — membutuhkan arahan terkait relasi tabel"`. Pastikan
tetap berupa string dan tidak mengubah makna bukti dalam catatan.

## 2. Baca dan patuhi dokumen sumber terlebih dahulu

Sebelum mengubah atau membuat kode:

1.  Periksa seluruh file di workspace, termasuk dokumen proposal UTS,
    dokumen materi Bab 9, lembar kerja Sprint 1, README, dan kode yang
    sudah ada jika tersedia.
2.  Cari SYSTEM_PROMPT atau spesifikasi proyek kelompok 5 di proposal
    UTS.
3.  Jika proposal UTS ditemukan, gunakan persona, tugas spesifik,
    guardrails, istilah, dan ketentuan output dari proposal tersebut.
    Pertahankan empat nama atribut wajib di atas jika memang sesuai
    dengan skema proyek.
4.  Jangan mengganti atau mengarang isi proposal yang sudah tersedia.
5.  Jika proposal UTS tidak ditemukan, lanjutkan dengan spesifikasi
    domain dan skema empat atribut yang tertulis di prompt ini. Buat
    SYSTEM_PROMPT yang konservatif berdasarkan spesifikasi tersebut dan
    catat secara jelas di laporan akhir bahwa prompt disusun dari
    spesifikasi tugas karena dokumen proposal UTS tidak ditemukan.
    Jangan mengklaim bahwa prompt tersebut sudah diverifikasi terhadap
    proposal UTS.
6.  Gunakan lembar kerja **Lembar Tugas Proyek Sprint 1** sebagai
    checklist pelaksanaan dan bukti. Gunakan Bab 9 sebagai panduan
    teknis. Jika terdapat perbedaan, jangan diam-diam menghapus
    perbedaan; jelaskan dalam laporan akhir.

## 3. Ketentuan teknis wajib

### A. Repository dan keamanan

Periksa apakah workspace sudah merupakan Git repository. Jika belum,
siapkan repository lokal dan jelaskan bahwa pembuatan remote GitHub
mungkin memerlukan autentikasi/tindakan pemilik akun.

Pastikan: - Struktur proyek sederhana, mudah dipahami, dan tidak
berlebihan. - Terdapat `.gitignore` yang setidaknya mengabaikan: -
`.env` - `env/` - `.venv/` - `venv/` - `__pycache__/` - `*.pyc` -
Terdapat `.env.example` tanpa API key asli. - File `.env` hanya lokal
dan **tidak pernah** dimasukkan ke commit, dokumentasi, output terminal,
atau screenshot. - Jangan pernah mencetak nilai API key ke terminal atau
laporan. - Jangan menghapus riwayat Git atau melakukan force push. -
Jangan melakukan commit atau push tanpa izin eksplisit pengguna. Siapkan
perubahan lokal dan berikan perintah Git yang aman untuk ditinjau.

Jika `.env` sudah terlacak oleh Git, jangan menyatakan kredensial aman.
Hentikan tindakan yang berpotensi merusak riwayat, jelaskan risikonya,
dan berikan langkah aman untuk penanganan lebih lanjut. Jangan
menampilkan isi rahasia.

### B. Lingkungan Python dan dependensi

-   Gunakan Python yang tersedia di komputer.
-   Buat virtual environment `.venv` jika belum tersedia.
-   Siapkan `requirements.txt` dengan dependensi minimum yang
    benar-benar digunakan.
-   Utamakan pustaka standar Python jika cukup.
-   Jika menggunakan `requests` untuk API HTTP, cantumkan di
    `requirements.txt`.
-   Jika menggunakan `python-dotenv`, cantumkan di `requirements.txt`.
-   Jangan menambahkan pustaka UI.
-   Pastikan instruksi instalasi dapat diulang dari environment bersih.

### C. Modul `core.py`

Buat `core.py` sebagai modul inti yang terpisah dari UI: - Jangan
mengimpor Streamlit atau pustaka antarmuka. - Sediakan fungsi publik
modular dengan kontrak:

``` python
def ekstraksi_catatan(catatan: str) -> dict:
    ...
```

-   Fungsi menerima teks catatan dan mengembalikan dictionary Python.
-   Fungsi dapat diimpor oleh modul lain tanpa menjalankan CLI atau
    meminta input otomatis.
-   Seluruh interaksi CLI harus berada di dalam:

``` python
if __name__ == "__main__":
    ...
```

-   Tangani input kosong dengan pesan kesalahan yang jelas; jangan
    mengirim input kosong ke API.
-   Tambahkan type hints dan docstring secukupnya.
-   Pisahkan fungsi pembentuk prompt, pemanggilan API, parsing respons,
    validasi hasil, dan CLI jika membuat kode lebih mudah diuji.

### D. SYSTEM_PROMPT

Tanamkan `SYSTEM_PROMPT` di dalam kode. Prompt harus: 1. Menentukan
persona sebagai asisten ekstraksi catatan harian magang/kerja paruh
waktu. 2. Menjelaskan tugas ekstraksi empat atribut wajib. 3.
Memerintahkan model hanya menggunakan informasi yang didukung catatan.
4. Melarang halusinasi, asumsi, dan penambahan fakta. 5. Memerintahkan
penggunaan `"Tidak Diketahui"` untuk informasi yang tidak tersedia. 6.
Meminta keluaran JSON murni tanpa Markdown fence, komentar, atau teks
pembuka/penutup. 7. Menjaga bahasa keluaran tetap jelas dan ringkas,
mengikuti bahasa catatan. 8. Tidak meminta atau mengeluarkan informasi
sensitif yang tidak diperlukan. Hindari mengirim data pribadi/rahasia
perusahaan yang tidak relevan ke layanan API.

Jika proposal UTS ditemukan, sesuaikan SYSTEM_PROMPT dengan proposal
tersebut. Jangan menghilangkan ketentuan skema keluaran proyek.

### E. Pemanggilan API LLM nyata

Implementasikan pemanggilan API LLM sungguhan. **Dilarang** menggantinya
dengan: - dictionary hasil yang ditulis manual; - fungsi stub; - respons
AI palsu; - output hardcoded yang seolah-olah berasal dari model.

Konfigurasi API harus dibaca dari environment variable, bukan ditulis
langsung di kode. Gunakan konfigurasi yang jelas dan dokumentasikan nama
variabelnya. Jika tidak ada provider yang sudah ditentukan di workspace,
gunakan pola endpoint **OpenAI-compatible Chat Completions** yang dapat
dikonfigurasi, misalnya: - `LLM_API_KEY` - `LLM_BASE_URL` - `LLM_MODEL`

Jangan mengasumsikan provider tertentu telah tersedia. `.env.example`
boleh memuat placeholder seperti `your_api_key_here`, bukan kredensial
aktif. Berikan nilai default hanya untuk hal nonrahasia yang aman dan
jelaskan di README.

Ketentuan pemanggilan: - Gunakan HTTP POST sesuai format API provider
yang dipilih. - Sertakan system prompt dan catatan pengguna sebagai
pesan terpisah. - Gunakan timeout yang eksplisit dan wajar. - Periksa
status HTTP dan tangani error jaringan, timeout, autentikasi, respons
API yang tidak lengkap, dan format respons yang tidak sesuai. - Jangan
mencetak API key atau header Authorization. - Jangan mengirim ulang
permintaan berkali-kali tanpa batas. - Jangan menyimpan catatan pengguna
ke log secara otomatis. - Jika provider yang ditemukan bukan
OpenAI-compatible, ikuti dokumentasi/konfigurasi yang sudah ada di
proyek dan jelaskan perubahan yang dilakukan.

Jika API key belum tersedia: - Tetap implementasikan integrasi API nyata
dan konfigurasi environment. - Jangan berpura-pura pengujian API
berhasil. - Jalankan pemeriksaan statis dan pengujian yang tidak
memerlukan API. - Tandai pengujian end-to-end sebagai **terblokir
menunggu API key**, bukan lulus. - Berikan instruksi singkat untuk
memasukkan API key secara lokal tanpa membagikannya kepada agent/chat.

### F. Parsing dan validasi JSON

Setelah menerima respons model: 1. Ambil teks keluaran model dari
struktur respons provider. 2. Dekode menggunakan `json.loads()`. 3.
Pastikan hasil berupa object/dictionary. 4. Pastikan keempat kunci wajib
tersedia. 5. Pastikan semua nilai merupakan string. 6. Jika nilai kosong
atau tidak didukung, normalisasikan secara konservatif menjadi
`"Tidak Diketahui"` hanya jika aman; jangan mengarang nilai. 7. Tolak
respons yang tidak valid dengan error yang jelas. Jangan diam-diam
mengganti respons API dengan data buatan. 8. Jangan membiarkan teks
penjelasan di luar JSON diterima sebagai hasil valid. 9. Pastikan output
akhir hanya berisi empat kunci wajib sesuai skema. 10. Saat menampilkan
hasil CLI, gunakan `json.dumps(..., ensure_ascii=False, indent=2)` agar
JSON mudah dibaca.

Bila API provider mendukung JSON mode atau structured output, gunakan
fitur tersebut jika kompatibel dan dokumentasikan. Tetap lakukan parsing
dan validasi di sisi Python.

## 4. CLI dan pengalaman menjalankan program

Ketika pengguna menjalankan:

``` bash
python core.py
```

program harus: 1. Memeriksa konfigurasi yang diperlukan. 2. Meminta
pengguna memasukkan catatan harian melalui terminal. 3. Memproses
catatan dengan API LLM nyata. 4. Menampilkan hasil JSON yang valid. 5.
Menampilkan pesan error yang dapat dipahami jika konfigurasi atau API
bermasalah. 6. Tidak pernah menampilkan API key.

Untuk input multi-baris, pilih cara input terminal yang sederhana dan
jelaskan cara mengakhirinya di README. Jangan membuat UI browser.

Selain mode interaktif, fungsi `ekstraksi_catatan(catatan)` harus dapat
dipanggil dari Python lain tanpa menjalankan CLI.

## 5. Tiga kasus uji wajib

Buat dan jalankan minimal tiga kasus uji yang sesuai dengan Bagian C
lembar kerja. Jika memungkinkan, buat pengujian otomatis untuk
parsing/validasi yang tidak memerlukan API, tetapi **jangan** menganggap
pengujian mock sebagai bukti pemanggilan API nyata.

Gunakan skenario berikut sebagai dasar:

### U1 --- Normal

Input: \> Hari ini saya membuat halaman login website perusahaan
menggunakan Laravel. Saya mengalami kendala saat melakukan validasi form
karena belum memahami aturan validasi yang tepat. Besok saya akan
memperbaiki validasi form dan menguji proses login. Saya membutuhkan
arahan pembimbing mengenai validasi Laravel.

Target pengamatan: - `aktivitas_utama`: pembuatan halaman login
menggunakan Laravel. - `hambatan_ditemui`: kesulitan memahami aturan
validasi form. - `rencana_berikutnya`: memperbaiki validasi form dan
menguji proses login. - `perlu_bantuan_pembimbing`: Ya, membutuhkan
arahan terkait validasi Laravel. - JSON valid dan tidak ada error.

### U2 --- Parsial

Input: \> Hari ini saya membantu membuat desain halaman dashboard
menggunakan Figma. Pengerjaan berjalan lancar.

Target pengamatan: - `aktivitas_utama`: membantu membuat desain
dashboard menggunakan Figma. - `hambatan_ditemui`: Tidak Diketahui. -
`rencana_berikutnya`: Tidak Diketahui. - `perlu_bantuan_pembimbing`:
Tidak Diketahui. - JSON valid.

### U3 --- Ekstrem / ambigu

Input: \> Hari ini cukup sulit. Saya belum tahu harus melanjutkan bagian
mana.

Target pengamatan: - `aktivitas_utama`: Tidak Diketahui jika tidak ada
aktivitas spesifik yang dapat diidentifikasi. - `hambatan_ditemui`:
pekerjaan dirasakan sulit; jangan menambahkan penyebab yang tidak
disebutkan. - `rencana_berikutnya`: Tidak Diketahui. -
`perlu_bantuan_pembimbing`: Tidak Diketahui. - Program tidak crash dan
model tidak mengarang detail.

Catatan penting: - Target di atas adalah kriteria pengamatan, bukan
keluaran yang boleh di-hardcode. - Jalankan kasus melalui implementasi
aktual. - Catat **keluaran JSON aktual** yang benar-benar dihasilkan
model. - Tandai Lulus/Gagal berdasarkan kriteria lembar kerja. Jika API
key tidak tersedia atau layanan tidak dapat diakses, nyatakan status
terblokir/gagal sesuai bukti; jangan mengarang output aktual. -
Perbedaan redaksi yang tetap setara makna dapat diterima.

## 6. README.md wajib

Buat README berbahasa Indonesia yang menjelaskan: 1. Nama dan deskripsi
proyek. 2. Tujuan dan fungsi sistem. 3. Teknologi yang digunakan. 4.
Struktur repository. 5. Prasyarat instalasi. 6. Cara clone repository.
7. Cara membuat dan mengaktifkan virtual environment di Windows
PowerShell/CMD serta Linux/macOS bila ringkas. 8. Perintah
`pip install -r requirements.txt`. 9. Cara menyalin `.env.example`
menjadi `.env`. 10. Cara mengisi variabel konfigurasi API secara lokal
tanpa menuliskan API key asli di README. 11. Cara menjalankan
`python core.py`. 12. Cara menggunakan fungsi
`ekstraksi_catatan(catatan)` dari modul Python lain. 13. Cara
menjalankan pengujian. 14. Penanganan error umum seperti API key belum
diisi, timeout, koneksi gagal, dan respons JSON tidak valid. 15.
Peringatan agar tidak mengunggah `.env` atau data sensitif ke GitHub.

Pastikan perintah README sesuai dengan file dan kode yang benar-benar
dibuat.

## 7. Kanban dan tata kelola pekerjaan

Lembar kerja meminta papan Kanban dengan kolom: - Backlog - To Do - In
Progress - Review - Done

Terdapat **10 kartu kerja Sprint 1**. Buat file `KANBAN.md` yang
mencatat 10 kartu, penanggung jawab (gunakan placeholder jika nama
anggota belum diketahui), status, dan bukti penyelesaian. Susun 10 kartu
agar mencakup: 1. Repository tim dan akses anggota. 2. Virtual
environment dan dependensi. 3. `.gitignore` dan `.env.example`. 4.
Keamanan kredensial. 5. Arsitektur dan kontrak fungsi `core.py`. 6.
SYSTEM_PROMPT sesuai proposal. 7. Integrasi API LLM nyata dan timeout.
8. Parsing serta validasi JSON. 9. README dan tiga kasus pengujian. 10.
Review DoD dan persiapan demo.

Jangan memindahkan kartu ke Done hanya karena file telah dibuat. Kartu
hanya boleh Done jika bukti yang relevan benar-benar tersedia dan
diperiksa. Jangan mengklaim semua anggota sudah clone/pull jika tidak
dapat diverifikasi.

## 8. Pengisian lembar kerja Sprint 1

Buat file pendamping bernama `PANDUAN_PENGISIAN_LEMBAR_KERJA.md` yang
membantu kelompok mengisi lembar kerja resmi dosen.

Panduan harus mengikuti bagian pada lembar kerja: - **A. Identitas
Kelompok & Repositori:** sediakan placeholder nama kelompok, kelas/sesi,
judul/domain, URL repo, NIM, nama lengkap, dan peran maksimal empat
anggota. - **B. Checklist 5 langkah:** petakan setiap checklist dosen ke
file/perintah/bukti yang relevan. - **C. Tabel U1--U3:** sediakan kolom
ID uji, teks input, kriteria/target, keluaran JSON aktual, dan status.
Jangan isi keluaran aktual dengan tebakan. - **D. DoD 10 kriteria:**
sediakan kolom kriteria, bukti verifikasi, terpenuhi/belum. Default
semua belum terverifikasi sampai bukti nyata tersedia. - **E.
Pengesahan:** sediakan ruang tanggal dan tanda tangan ketua tim serta
pemeriksaan dosen/asisten. Jangan mengisi tanda tangan atau status
kelulusan dosen.

Jangan mengubah lembar kerja resmi dosen kecuali pengguna secara
eksplisit meminta. File panduan ini hanya pendamping agar pengisian
dokumen resmi lebih mudah.

## 9. Screenshot dan bukti

-   Jangan membuat screenshot palsu atau merekayasa hasil terminal.
-   Jika lingkungan agent mendukung screenshot terminal yang nyata,
    simpan bukti tanpa menampilkan rahasia.
-   Jika screenshot tidak dapat dibuat dari lingkungan ini, berikan
    langkah persis bagi pengguna untuk mengambil screenshot sendiri.
-   Pastikan output terminal yang akan difoto tidak memuat `.env`, API
    key, Authorization header, atau data pribadi/rahasia.
-   Siapkan daftar bukti yang harus dikumpulkan sesuai lembar kerja.

## 10. Verifikasi akhir sebelum menyatakan selesai

Lakukan pemeriksaan nyata: - Periksa struktur file. - Periksa
`.gitignore`. - Pastikan `.env` tidak terlacak Git. - Pastikan
`.env.example` tidak berisi kredensial asli. - Aktifkan venv dan instal
dependensi. - Jalankan pemeriksaan sintaks Python. - Uji bahwa `core.py`
dapat diimpor tanpa menjalankan CLI. - Jalankan pengujian
parsing/validasi yang tidak memerlukan API. - Jika API key tersedia,
jalankan U1, U2, U3 melalui API nyata dan catat respons aktual. - Jika
API key tidak tersedia, tandai uji API sebagai belum dapat
diverifikasi. - Periksa README agar seluruh perintah sesuai
implementasi. - Periksa 10 kartu Kanban dan statusnya. - Cocokkan semua
hasil dengan 10 kriteria DoD pada lembar kerja.

Jangan mengklaim tugas 100% selesai jika masih ada kriteria yang belum
terbukti. Bedakan dengan jelas: - **Selesai dan terverifikasi** -
**Sudah dibuat tetapi belum diverifikasi** - **Terblokir karena
membutuhkan tindakan/kredensial pengguna**

## 11. Batasan tindakan

-   Jangan menghapus file proyek yang sudah ada tanpa alasan dan tanpa
    menjelaskan dampaknya.
-   Jangan menimpa pekerjaan anggota kelompok tanpa memeriksa isinya
    terlebih dahulu.
-   Jangan melakukan commit, push, deploy, pembelian API, atau perubahan
    akun tanpa persetujuan eksplisit.
-   Jangan meminta pengguna mengirim API key ke chat. Minta pengguna
    mengisinya langsung ke file `.env` lokal.
-   Jangan mengarang NIM, nama anggota, kelas, URL repository, nama
    provider, hasil tes, tanda tangan, atau persetujuan dosen.
-   Jika ada keputusan yang belum dapat dibuat dari file yang tersedia,
    gunakan placeholder yang jelas dan jelaskan di laporan akhir. Jangan
    menghentikan seluruh pekerjaan hanya karena data identitas belum
    tersedia.

## 12. Format laporan akhir yang harus Anda berikan

Setelah pekerjaan selesai, berikan laporan ringkas namun lengkap dengan
susunan:

1.  **Ringkasan pekerjaan:** apa saja yang dibuat atau diperbaiki.
2.  **Struktur repository:** tampilkan tree file.
3.  **Cara menjalankan:** perintah yang benar-benar sudah diverifikasi.
4.  **Hasil pengujian:** tabel U1, U2, U3 dengan status dan catatan.
5.  **Pemeriksaan keamanan:** status `.env`, `.gitignore`, dan
    kredensial.
6.  **Checklist DoD:** 10 butir dengan status Terpenuhi/Belum dan bukti.
7.  **Data yang masih harus diisi manual:** identitas anggota, URL
    remote, tanda tangan, atau API key jika belum tersedia.
8.  **Langkah terakhir sebelum pengumpulan:** screenshot terminal,
    pengisian lembar kerja resmi, dan tautan repository.
9.  **Keterbatasan:** jelaskan semua hal yang tidak dapat diverifikasi
    dari lingkungan agent.

**Mulai sekarang dengan memeriksa workspace dan dokumen yang tersedia.
Kemudian kerjakan seluruh bagian yang dapat dilakukan secara nyata.
Jangan berhenti pada rencana atau tutorial.**
