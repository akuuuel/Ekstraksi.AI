# Ekstraksi Ringkasan Catatan Harian Magang / Kerja Paruh Waktu (Sprint 1)

Purwarupa logika inti (*core logic*) untuk proyek mata kuliah **Kecerdasan Buatan Praktis (MK230) — Kelompok 5 (Sprint 1)**. Sistem ini menerima catatan harian magang atau kerja paruh waktu dalam bentuk teks bebas, lalu mengekstrak informasi pentingnya menjadi JSON terstruktur menggunakan pemanggilan API LLM nyata.

> **Catatan Ruang Lingkup Sprint 1:** Proyek ini berfokus pada modul otak sistem (`core.py`), pengelolaan kredensial yang aman, dan pengujian terstruktur di terminal. Antarmuka web/UI (seperti Streamlit) ditunda ke Sprint 2.

---

## Tujuan dan Fungsi Sistem

Sistem mengekstrak teks catatan harian menjadi satu objek JSON murni dengan tepat empat atribut wajib:

- `aktivitas_utama`: Aktivitas utama yang dilakukan sesuai catatan.
- `hambatan_ditemui`: Kendala atau hambatan yang dialami saat bekerja.
- `rencana_berikutnya`: Rencana tindak lanjut yang tertulis di catatan.
- `perlu_bantuan_pembimbing`: Status kebutuhan bantuan pembimbing (`"Ya"`, `"Tidak"`, atau `"Tidak Diketahui"`, dapat disertai alasan singkat yang didukung catatan).

Jika informasi tidak tersedia atau tidak dapat disimpulkan secara aman dari catatan, atribut diisi dengan `"Tidak Diketahui"`. Sistem dilarang mengarang fakta (*hallucination*) atau menambahkan atribut di luar empat kunci wajib.

---

## Teknologi yang Digunakan

- **Python 3.10+** (direkomendasikan)
- **`requests`** — pengiriman permintaan HTTP POST nyata ke endpoint API LLM OpenAI-compatible
- **`python-dotenv`** — pembacaan konfigurasi lokal dari file `.env`
- **`unittest` & `json`** (pustaka standar Python) — pengujian unit non-API, parsing, dan validasi JSON

---

## Struktur Repository

```text
Ekstraksi_AI/
├── .env.example                       # Template variabel environment (tanpa API key asli)
├── .gitignore                         # Daftar file/folder yang diabaikan Git (.env, .venv, dll.)
├── KANBAN.md                          # Papan Kanban 10 kartu Sprint 1
├── Lembar Tugas Proyek Sprint 1.pdf   # Lembar kerja resmi MK230 Sprint 1
├── README.md                          # Dokumentasi proyek dan panduan menjalankan program
├── SLIDE_PRESENTASI_SPRINT_1.md       # Materi presentasi Sprint 1
├── core.py                            # Modul inti ekstraksi catatan + antarmuka CLI
├── mulai.py                           # Peluncur otomatis 1 perintah (.venv, deps, .env -> core.py)
├── requirements.txt                   # Daftar dependensi minimum Python
└── tests/
    └── test_core.py                   # Pengujian unit lokal (non-API) untuk core.py
```

*(File `.env` dan folder `.venv/` dibuat secara lokal di komputer masing-masing dan tidak dimasukkan ke Git.)*

---

## Prasyarat Instalasi

1. **Python 3.10 atau lebih baru** terpasang dan tersedia di terminal (`python --version`).
2. **Git** terpasang untuk mengelola dan menyinkronkan repository tim.
3. **API Key LLM** aktif dari provider yang mendukung endpoint OpenAI-compatible Chat Completions (misalnya OpenAI, Groq, OpenRouter, atau endpoint kompatibel lainnya).

---

## Panduan Cepat Setelah `git clone` (Untuk Anggota Kelompok)

Supaya aman, file `.env` (API key) dan `.venv/` **tidak** diunggah ke GitHub. Setelah melakukan `git clone`, gunakan peluncur otomatis **`mulai.py`** agar tidak perlu menyiapkan `.venv` dan `pip install` secara manual:

```bash
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
python mulai.py
```

Saat dijalankan pertama kali, `mulai.py` otomatis membuat `.venv`, menginstal `requirements.txt`, dan menyalin `.env.example` menjadi `.env`. Anda tinggal mengisi `LLM_API_KEY` di file `.env` lokal lalu jalankan ulang `python mulai.py`.

<details>
<summary>Atau langkah manual satu per satu (PowerShell / Git Bash)</summary>

### Windows PowerShell
```powershell
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
*(Jika PowerShell memblokir aktivasi `.venv`, jalankan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` sekali terlebih dahulu.)*

### Git Bash
```bash
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
```

</details>

### Isi `.env` Lokal Sebelum Menjalankan Program
Buka file `.env` yang baru dibuat, lalu isi `LLM_API_KEY` (minta key kelompok lewat chat pribadi atau buat API key gratis di `console.groq.com`, **jangan** lewat GitHub). Nilai default di `.env.example` sudah disesuaikan dengan konfigurasi Groq yang dipakai kelompok:

```env
LLM_API_KEY=isi_api_key_groq_anda_di_sini
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=openai/gpt-oss-20b
LLM_TIMEOUT_SECONDS=30
LLM_USE_JSON_MODE=true
```

Setelah `.env` disimpan, langsung jalankan:
```bash
python mulai.py
```
*(Atau dengan `.venv` aktif: `python -m unittest discover -s tests -v` dan `python core.py`.)*

---

## Cara Clone Repository

Jalankan perintah berikut untuk mengunduh repository tim:

```bash
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
```

---

## Cara Membuat dan Mengaktifkan Virtual Environment

Buat virtual environment `.venv` di folder root proyek:

### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(Jika PowerShell memblokir eksekusi skrip, jalankan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` terlebih dahulu.)*

### Windows Command Prompt (CMD)
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## Instalasi Dependensi

Pastikan virtual environment `.venv` sudah aktif, lalu jalankan:

```bash
pip install -r requirements.txt
```

---

## Konfigurasi Environment (`.env`)

1. Salin `.env.example` menjadi `.env`:
   - **Windows PowerShell:**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **Windows CMD:**
     ```cmd
     copy .env.example .env
     ```
   - **Linux / macOS:**
     ```bash
     cp .env.example .env
     ```

2. Buka file `.env` di editor lokal Anda dan isi konfigurasi berikut (jangan pernah menuliskan API key asli ke `README.md`, kode sumber, atau chat):

| Variabel | Wajib | Nilai Default Aman | Penjelasan |
| --- | --- | --- | --- |
| `LLM_API_KEY` | Ya | *(tidak ada — isi sendiri)* | API key rahasia dari provider LLM Anda. |
| `LLM_BASE_URL` | Tidak | `https://api.openai.com/v1` | Base URL endpoint OpenAI-compatible (atau URL lengkap `/chat/completions`). |
| `LLM_MODEL` | Tidak | `gpt-4o-mini` | Nama model yang tersedia pada provider pilihan Anda. |
| `LLM_TIMEOUT_SECONDS` | Tidak | `30` | Batas waktu tunggu permintaan API dalam detik (harus `> 0`). |
| `LLM_USE_JSON_MODE` | Tidak | `false` | Ubah ke `true` hanya jika provider/model mendukung `response_format={"type": "json_object"}`. |

---

## Cara Menjalankan Program (`python core.py`)

Dengan virtual environment aktif dan `.env` terisi, jalankan:

```bash
python core.py
```

### Cara Memasukkan Catatan Multi-Baris di Terminal
1. Ketik atau tempel (*paste*) teks catatan harian Anda di terminal.
2. Untuk mengakhiri input dan mulai memproses:
   - Tekan **Enter** pada baris kosong setelah baris terakhir catatan, **atau**
   - Ketik `END` pada baris baru lalu tekan **Enter**, **atau**
   - Tekan tombol EOF (`Ctrl+Z` lalu `Enter` di Windows, atau `Ctrl+D` di Linux/macOS).
3. Program akan mengirim catatan ke API LLM dan menampilkan hasil JSON yang sudah divalidasi dengan `json.dumps(..., ensure_ascii=False, indent=2)`.

---

## Cara Menggunakan `ekstraksi_catatan(catatan)` dari Modul Python Lain

Fungsi publik `ekstraksi_catatan(catatan: str) -> dict` dapat diimpor langsung oleh modul lain (misalnya antarmuka Streamlit pada Sprint 2) tanpa memicu CLI:

```python
from core import CoreError, ekstraksi_catatan

catatan = (
    "Hari ini saya membuat halaman login menggunakan Laravel. "
    "Saya mengalami kendala pada validasi form dan membutuhkan arahan pembimbing."
)

try:
    hasil = ekstraksi_catatan(catatan)
    print(hasil)
except (CoreError, ValueError, TypeError) as err:
    print(f"Terjadi kesalahan: {err}")
```

---

## Cara Menjalankan Pengujian

### 1. Pengujian Unit Otomatis (Non-API)
Untuk memeriksa validasi input, konfigurasi, parsing/validasi JSON, dan penanganan error HTTP/jaringan (tanpa memanggil API nyata):

```bash
python -m unittest discover -s tests -v
```

### 2. Pengujian Manual End-to-End melalui API Nyata (`U1`–`U3`)
Uji unit tidak menggantikan uji API nyata. Setelah `.env` diisi API key yang valid, jalankan `python core.py` untuk menguji tiga skenario wajib (`U1` Normal, `U2` Parsial, `U3` Ekstrem/Ambigu) dan catat keluaran JSON aktualnya ke [Lembar Tugas Proyek Sprint 1.pdf](Lembar%20Tugas%20Proyek%20Sprint%201.pdf).

---

## Penanganan Error Umum

- **API key belum diisi / masih placeholder (`ConfigurationError`):**
  Pastikan file `.env` sudah dibuat dari `.env.example` dan `LLM_API_KEY` berisi kunci aktif, bukan `your_api_key_here`.
- **Autentikasi ditolak (`HTTP 401` / `403`):**
  Periksa apakah `LLM_API_KEY` masih berlaku dan sesuai dengan `LLM_BASE_URL` provider yang digunakan.
- **Permintaan timeout (`LLMAPIError`):**
  Koneksi lambat atau server belum merespons dalam batas `LLM_TIMEOUT_SECONDS`. Naikkan nilai timeout (misalnya `45` atau `60`) dan periksa koneksi internet.
- **Koneksi gagal (`ConnectionError`):**
  Periksa koneksi jaringan lokal dan pastikan `LLM_BASE_URL` diawali `http://` atau `https://` serta ditulis dengan benar.
- **Respons JSON tidak valid (`ResponseValidationError`):**
  Model mengeluarkan teks di luar JSON murni, Markdown fence, kunci kurang/berlebih, atau nilai non-string. Coba ulangi atau gunakan model yang lebih patuh instruksi JSON (atau aktifkan `LLM_USE_JSON_MODE=true` jika didukung provider).

---

## Peringatan Keamanan

> **PERINGATAN:**
> - **JANGAN PERNAH** mengunggah, melakukan `git add`, atau meng-commit file `.env` ke GitHub.
> - **JANGAN PERNAH** menyalin API key asli ke `README.md`, `core.py`, commit message, chat, atau tangkapan layar (*screenshot*) pengumpulan tugas.
> - Selalu jalankan `git status` sebelum `git commit` untuk memastikan hanya file aman yang akan direkam.
