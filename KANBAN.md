# Papan Kanban Sprint 1 — Kelompok 5 (MK230)

Dokumen ini mencatat status aktual **10 kartu kerja Sprint 1** sesuai kolom wajib pada lembar kerja: **Backlog**, **To Do**, **In Progress**, **Review**, dan **Done**.

> **Aturan Status Jujur:** Kartu hanya dipindahkan ke **Done** setelah bukti teknis nyata (eksekusi lokal, unit test, dan/atau output API aktual) benar-benar dijalankan dan diperiksa.

---

## Ringkasan Papan Kanban

### Backlog
- *(Kosong — seluruh 10 kartu Sprint 1 sudah masuk antrean kerja aktif)*

### To Do
- **Kartu 10:** Review DoD dan persiapan demo *(menunggu pelengkapan identitas kelompok, screenshot final, push GitHub, dan latihan demo 3–5 menit)*

### In Progress
- **Kartu 1:** Repository tim dan akses anggota *(Git lokal pada branch `master` sudah aktif, menunggu push ke remote GitHub tim dan `git pull` oleh semua anggota)*
- **Kartu 4:** Keamanan kredensial *(`.env` lokal sudah dibuat dan berfungsi aman tanpa tercetak di terminal; perlu verifikasi `git status --ignored` dan `git log` sebelum push)*

### Review
- **Kartu 3:** `.gitignore` dan `.env.example` *(file sudah dibuat; menunggu pemeriksaan `git status --ignored` sebelum push)*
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
| 1 | Repository tim dan akses anggota | `[Anggota 1 - Ketua Tim]` | **In Progress** | Git lokal pada branch `master` terdeteksi di terminal; URL remote GitHub tim dan bukti `git pull` semua anggota belum tersedia. |
| 2 | Virtual environment dan dependensi | `[Anggota 2]` | **Done** | `.venv` (Python 3.14.4) aktif, `requirements.txt` (`requests`, `python-dotenv`) terinstal, dan `python -m unittest discover -s tests -v` lulus (`Ran 16 tests in 0.016s - OK`). |
| 3 | `.gitignore` dan `.env.example` | `[Anggota 2]` | **Review** | File `.gitignore` dan `.env.example` sudah dibuat tanpa API key asli; perlu dicek dengan `git status --ignored` sebelum push ke GitHub. |
| 4 | Keamanan kredensial | `[Anggota 1 - Ketua Tim]` | **In Progress** | `.env` lokal sudah dibuat dan berfungsi tanpa mencetak rahasia ke terminal; perlu memastikan `.env` dan `pyrefly.toml` tidak masuk staging/riwayat commit (`git log`) serta screenshot bersih. |
| 5 | Arsitektur dan kontrak fungsi `core.py` | `[Anggota 3]` | **Done** | `core.py` terpisah dari UI, fungsi `ekstraksi_catatan(catatan: str) -> dict` dapat diimpor tanpa memicu CLI (teruji di `unittest`), dan CLI berjalan normal di terminal. |
| 6 | `SYSTEM_PROMPT` sesuai proposal | `[Anggota 3]` | **Review** | `SYSTEM_PROMPT` tertanam di `core.py` dan terbukti akurat pada `U1`–`U3`; dokumen Proposal UTS belum ada di workspace sehingga perlu dicek tim bila dokumen tersedia. |
| 7 | Integrasi API LLM nyata dan timeout | `[Anggota 4]` | **Done** | `call_llm_api()` mengirim HTTP POST nyata ke API LLM (`https://api.groq.com/openai/v1`) dengan `timeout` eksplisit serta menangani error HTTP 429/404 secara aman tanpa membocorkan key. |
| 8 | Parsing serta validasi JSON | `[Anggota 4]` | **Done** | `parse_and_validate_output()` dan `json.dumps` terverifikasi lulus 16/16 unit test serta menghasilkan JSON valid 4 atribut pada `U1`, `U2`, dan `U3`. |
| 9 | `README.md` dan tiga kasus pengujian | `[Anggota 2 / Anggota 3]` | **Review** | `README.md` (15 poin) selesai, `16/16` unit test lulus, dan `U1`–`U3` lulus di terminal dengan keluaran aktual tercatat di `PANDUAN_PENGISIAN_LEMBAR_KERJA.md`; tinggal verifikasi clone/instalasi oleh anggota tim. |
| 10 | Review DoD dan persiapan demo | `[Seluruh Anggota]` | **To Do** | Menunggu pengisian identitas anggota & hasil `U1`–`U3` ke PDF resmi, pengambilan screenshot terminal bersih, push ke GitHub, dan latihan demo 3–5 menit. |
