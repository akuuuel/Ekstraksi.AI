# Papan Kanban Sprint 1 — Kelompok 5 (MK230)

Dokumen ini mencatat status aktual **10 kartu kerja Sprint 1** sesuai kolom wajib pada lembar kerja: **Backlog**, **To Do**, **In Progress**, **Review**, dan **Done**.

> **Aturan Status Jujur:** Kartu hanya dipindahkan ke **Done** setelah bukti teknis nyata (eksekusi lokal, unit test, dan/atau output API aktual) benar-benar dijalankan dan diperiksa.

---

## Ringkasan Papan Kanban

### Backlog
- *(Kosong — seluruh 10 kartu Sprint 1 sudah masuk antrean kerja aktif)*

### To Do
- **Kartu 10:** Review DoD dan persiapan demo *(alur demo 3–5 menit sudah disiapkan di `PANDUAN_PENGISIAN_LEMBAR_KERJA.md`; tinggal melengkapi identitas anggota, screenshot final, dan mengisi PDF resmi)*

### In Progress
- **Kartu 1:** Repository tim dan akses anggota *(repository GitHub `https://github.com/akuuuel/Ekstraksi.AI` pada branch `main` sudah aktif dan di-push; menunggu konfirmasi `git clone`/`git pull` dari seluruh anggota)*
- **Kartu 4:** Keamanan kredensial *(`.env` lokal aman tanpa tercetak di output dan tidak di-commit; pastikan tampilan repo GitHub bersih tanpa `.env` serta screenshot bebas rahasia)*

### Review
- **Kartu 3:** `.gitignore` dan `.env.example` *(file sudah dibuat tanpa API key asli dan ter-push ke `main`; tinggal konfirmasi `git status --ignored` oleh tim)*
- **Kartu 6:** `SYSTEM_PROMPT` sesuai proposal *(`SYSTEM_PROMPT` sudah teruji pada `U1`–`U3`; dokumen Proposal UTS tidak tersedia di workspace sehingga tetap perlu dicocokkan tim bila dokumen tersedia)*
- **Kartu 9:** `README.md` dan tiga kasus pengujian *(`U1`, `U2`, `U3` lulus via API nyata dan `16/16` unit test lulus; menunggu verifikasi clone/instalasi dari `README.md` oleh anggota tim lain)*

### Done
- **Kartu 2:** Virtual environment dan dependensi *(`.venv` Python 3.14.4 aktif, `requests` & `python-dotenv` terpasang, dan `python -m unittest discover -s tests -v` lulus 16/16 dalam `0.016s`)*
- **Kartu 5:** Arsitektur dan kontrak fungsi `core.py` *(`core.py` dapat diimpor bersih tanpa memicu CLI, CLI terbungkus di `if __name__ == "__main__":`, dan `python core.py` berjalan lancar)*
- **Kartu 7:** Integrasi API LLM nyata dan timeout *(berhasil mengirim permintaan POST nyata ke endpoint OpenAI-compatible Groq dengan `timeout` eksplisit dan penanganan error HTTP 429/404 tanpa membocorkan API key)*
- **Kartu 8:** Parsing serta validasi JSON *(`json.loads()`, validasi tepat 4 kunci wajib, dan `json.dumps` terverifikasi lulus pada 16 unit test maupun keluaran aktual `U1`, `U2`, dan `U3`)*

---

## Detail 10 Kartu Kerja Sprint 1

| No | Kartu Kerja | Penanggung Jawab | Status Saat Ini | Bukti Penyelesaian & Kekurangan yang Tersisa |
| --- | --- | --- | --- | --- |
| 1 | Repository tim dan akses anggota | `Imran` (Ketua Tim) | **In Progress** | Repo GitHub `https://github.com/akuuuel/Ekstraksi.AI` (branch `main`, SHA-1) sudah aktif dan di-push; menunggu konfirmasi `git pull` seluruh anggota. |
| 2 | Virtual environment dan dependensi | `Arsan Haqqani Ansari` | **Done** | `.venv` (Python 3.14.4) aktif, `requirements.txt` (`requests`, `python-dotenv`) terinstal, dan `python -m unittest discover -s tests -v` lulus (`Ran 16 tests in 0.016s - OK`). |
| 3 | `.gitignore` dan `.env.example` | `Arsan Haqqani Ansari` | **Review** | File `.gitignore` dan `.env.example` sudah dibuat tanpa API key asli dan di-push ke `main`; menunggu pengecekan `git status --ignored` akhir. |
| 4 | Keamanan kredensial | `Imran` (Ketua Tim) | **In Progress** | `.env` lokal aman dan tidak tercetak di terminal; tinggal memastikan repo GitHub & screenshot pengumpulan bebas dari `.env`/API key. |
| 5 | Arsitektur dan kontrak fungsi `core.py` | `Khairiyah Reski Amalia` | **Done** | `core.py` terpisah dari UI, fungsi `ekstraksi_catatan(catatan: str) -> dict` dapat diimpor tanpa memicu CLI (teruji di `unittest`), dan CLI berjalan normal di terminal. |
| 6 | `SYSTEM_PROMPT` sesuai proposal | `Khairiyah Reski Amalia` | **Review** | `SYSTEM_PROMPT` tertanam di `core.py` dan terbukti akurat pada `U1`–`U3`; dokumen Proposal UTS belum ada di workspace sehingga perlu dicek tim bila dokumen tersedia. |
| 7 | Integrasi API LLM nyata dan timeout | `Muhammad Ilham Al-fikri` | **Done** | `call_llm_api()` mengirim HTTP POST nyata ke API LLM (`https://api.groq.com/openai/v1`) dengan `timeout` eksplisit serta menangani error HTTP 429/404 secara aman tanpa membocorkan key. |
| 8 | Parsing serta validasi JSON | `Muhammad Ilham Al-fikri` | **Done** | `parse_and_validate_output()` dan `json.dumps` terverifikasi lulus 16/16 unit test serta menghasilkan JSON valid 4 atribut pada `U1`, `U2`, dan `U3`. |
| 9 | `README.md` dan tiga kasus pengujian | `Muhammad Taufan Qurrahman` | **Review** | `README.md` (15 poin) selesai, `16/16` unit test lulus, dan `U1`–`U3` lulus di terminal dengan keluaran aktual tercatat di `PANDUAN_PENGISIAN_LEMBAR_KERJA.md`; tinggal verifikasi clone/instalasi oleh anggota tim. |
| 10 | Review DoD dan persiapan demo | `Seluruh Anggota (Koord: Imran & Muhammad Taufan Qurrahman)` | **To Do** | Alur demo 3–5 menit sudah tersedia di `PANDUAN_PENGISIAN_LEMBAR_KERJA.md`; menunggu pengisian identitas anggota & hasil `U1`–`U3` ke PDF resmi serta screenshot terminal. |
