"""Modul inti ekstraksi ringkasan catatan harian magang / kerja paruh waktu.

Modul ini dirancang terpisah dari antarmuka pengguna (UI) sehingga fungsi publik
``ekstraksi_catatan`` dapat diimpor langsung oleh modul lain (misalnya antarmuka
Sprint 2) tanpa memicu interaksi CLI.
"""

from __future__ import annotations

import json
import math
import os
import sys
from typing import Any, Callable

import requests
from dotenv import load_dotenv

REQUIRED_KEYS: tuple[str, ...] = (
    "aktivitas_utama",
    "hambatan_ditemui",
    "rencana_berikutnya",
    "perlu_bantuan_pembimbing",
)

FALLBACK_VALUE: str = "Tidak Diketahui"

DEFAULT_BASE_URL: str = "https://api.openai.com/v1"
DEFAULT_MODEL: str = "gpt-4o-mini"
DEFAULT_TIMEOUT_SECONDS: float = 30.0

PLACEHOLDER_API_KEYS: frozenset[str] = frozenset(
    {
        "your_api_key_here",
        "your-api-key-here",
        "isi_api_key_anda",
        "changeme",
        "replace_me",
        "api_key_here",
    }
)

SYSTEM_PROMPT: str = """Anda adalah asisten ekstraksi informasi catatan harian magang dan kerja paruh waktu.

Tugas Anda adalah mengekstrak isi catatan pengguna ke dalam SATU objek JSON murni dengan tepat empat kunci wajib berikut:
- "aktivitas_utama"
- "hambatan_ditemui"
- "rencana_berikutnya"
- "perlu_bantuan_pembimbing"

Aturan wajib:
1. Gunakan HANYA fakta yang tertulis secara eksplisit atau didukung langsung oleh catatan pengguna.
2. DILARANG mengarang fakta, berasumsi, menebak penyebab, atau menambahkan informasi di luar catatan.
3. Semua nilai atribut HARUS berupa string singkat, jelas, dan mengikuti bahasa catatan.
4. Jika suatu informasi tidak disebutkan atau tidak dapat disimpulkan secara aman dari catatan, isi nilainya dengan tepat "Tidak Diketahui".
5. Khusus untuk "perlu_bantuan_pembimbing":
   - Isi "Ya" jika catatan secara jelas menyatakan membutuhkan bantuan, arahan, atau bimbingan pembimbing (boleh menyertakan alasan singkat dari catatan, misalnya "Ya — membutuhkan arahan terkait validasi Laravel").
   - Isi "Tidak" jika catatan secara jelas menyatakan tidak membutuhkan bantuan atau dapat menyelesaikan pekerjaan sendiri.
   - Isi "Tidak Diketahui" jika catatan tidak memberikan informasi yang cukup mengenai kebutuhan bantuan pembimbing.
6. Jangan meminta, menyimpulkan, atau mengeluarkan data sensitif maupun rahasia perusahaan yang tidak diperlukan.
7. Kembalikan HANYA JSON murni yang valid tanpa blok kode Markdown (tanpa ```json atau ```), tanpa komentar, dan tanpa teks pembuka atau penutup apa pun."""


class CoreError(Exception):
    """Pengecualian dasar untuk seluruh kesalahan pada modul core."""


class ConfigurationError(CoreError):
    """Kesalahan pada konfigurasi environment atau kredensial API."""


class LLMAPIError(CoreError):
    """Kesalahan saat menghubungi atau menerima respons dari API LLM."""


class ResponseValidationError(CoreError):
    """Kesalahan saat mem-parsing atau memvalidasi keluaran JSON dari model."""


def _validate_note_input(catatan: str) -> str:
    """Memvalidasi masukan catatan agar berupa string yang tidak kosong."""
    if not isinstance(catatan, str):
        raise TypeError("Input catatan harus berupa string.")
    cleaned = catatan.strip()
    if not cleaned:
        raise ValueError("Catatan harian tidak boleh kosong.")
    return cleaned


def _parse_bool_flag(raw_value: str, var_name: str) -> bool:
    """Mengubah nilai environment string menjadi boolean secara eksplisit."""
    normalized = raw_value.strip().lower()
    if normalized in {"", "false", "0", "no", "tidak"}:
        return False
    if normalized in {"true", "1", "yes", "ya"}:
        return True
    raise ConfigurationError(
        f"Nilai {var_name} tidak valid ('{raw_value}'). Gunakan 'true' atau 'false'."
    )


def _sanitize_secret(text: str, secret: str) -> str:
    """Menghapus nilai rahasia dari pesan teks agar tidak bocor ke output."""
    if secret and secret in text:
        return text.replace(secret, "[REDACTED]")
    return text


def load_llm_config() -> dict[str, Any]:
    """Memuat dan memvalidasi konfigurasi API LLM dari environment variable.

    Membaca ``.env`` lokal bila tersedia tanpa mencetak atau menyimpan rahasia.
    """
    load_dotenv()

    api_key = os.getenv("LLM_API_KEY", "").strip()
    if not api_key or api_key.lower() in PLACEHOLDER_API_KEYS:
        raise ConfigurationError(
            "LLM_API_KEY belum diisi atau masih berupa placeholder. "
            "Salin .env.example menjadi .env lalu isi API key Anda secara lokal."
        )

    base_url = os.getenv("LLM_BASE_URL", DEFAULT_BASE_URL).strip()
    if not base_url or not (
        base_url.startswith("http://") or base_url.startswith("https://")
    ):
        raise ConfigurationError(
            "LLM_BASE_URL tidak valid. URL harus diawali http:// atau https://."
        )

    model = os.getenv("LLM_MODEL", DEFAULT_MODEL).strip()
    if not model:
        raise ConfigurationError("LLM_MODEL tidak boleh kosong.")

    raw_timeout = os.getenv("LLM_TIMEOUT_SECONDS", str(DEFAULT_TIMEOUT_SECONDS)).strip()
    try:
        timeout = float(raw_timeout)
    except ValueError as exc:
        raise ConfigurationError(
            "LLM_TIMEOUT_SECONDS harus berupa angka positif (misalnya 30)."
        ) from exc

    if not math.isfinite(timeout) or timeout <= 0:
        raise ConfigurationError(
            "LLM_TIMEOUT_SECONDS harus berupa angka lebih besar dari 0."
        )

    use_json_mode = _parse_bool_flag(
        os.getenv("LLM_USE_JSON_MODE", "false"),
        "LLM_USE_JSON_MODE",
    )

    return {
        "api_key": api_key,
        "base_url": base_url,
        "model": model,
        "timeout": timeout,
        "use_json_mode": use_json_mode,
    }


def build_messages(catatan: str) -> list[dict[str, str]]:
    """Menyusun daftar pesan system dan user untuk endpoint Chat Completions."""
    cleaned = _validate_note_input(catatan)
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": cleaned},
    ]


def build_chat_completions_url(base_url: str) -> str:
    """Membentuk URL endpoint Chat Completions dari base URL yang dikonfigurasi."""
    trimmed = base_url.rstrip("/")
    if trimmed.endswith("/chat/completions"):
        return trimmed
    return f"{trimmed}/chat/completions"


def _extract_safe_http_error_detail(response: requests.Response, api_key: str) -> str:
    """Mengekstrak pesan error singkat dari respons HTTP gagal secara aman."""
    try:
        payload = response.json()
    except ValueError:
        return ""

    if isinstance(payload, dict):
        error_obj = payload.get("error")
        if isinstance(error_obj, dict) and isinstance(error_obj.get("message"), str):
            return _sanitize_secret(error_obj["message"].strip(), api_key)
        if isinstance(payload.get("message"), str):
            return _sanitize_secret(payload["message"].strip(), api_key)
    return ""


def call_llm_api(
    messages: list[dict[str, str]],
    config: dict[str, Any],
) -> dict[str, Any]:
    """Mengirim permintaan HTTP POST nyata ke API LLM OpenAI-compatible."""
    url = build_chat_completions_url(config["base_url"])
    api_key = config["api_key"]
    timeout = config["timeout"]

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload: dict[str, Any] = {
        "model": config["model"],
        "messages": messages,
        "temperature": 0.0,
    }
    if config.get("use_json_mode"):
        payload["response_format"] = {"type": "json_object"}

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=timeout,
        )
    except requests.Timeout as exc:
        raise LLMAPIError(
            f"Permintaan ke API LLM melebihi batas waktu ({timeout} detik)."
        ) from exc
    except requests.ConnectionError as exc:
        raise LLMAPIError(
            "Gagal terhubung ke endpoint API LLM. Periksa koneksi jaringan dan LLM_BASE_URL."
        ) from exc
    except requests.RequestException as exc:
        safe_msg = _sanitize_secret(str(exc), api_key)
        raise LLMAPIError(f"Terjadi kesalahan jaringan saat memanggil API LLM: {safe_msg}") from exc

    if response.status_code in {401, 403}:
        raise LLMAPIError(
            f"Autentikasi API LLM ditolak (HTTP {response.status_code}). "
            "Periksa kembali LLM_API_KEY di file .env lokal Anda."
        )
    if response.status_code == 429:
        detail = _extract_safe_http_error_detail(response, api_key)
        suffix = f" Detail: {detail}" if detail else ""
        raise LLMAPIError(
            "Permintaan ditolak oleh API LLM karena batas kuota atau rate limit (HTTP 429)."
            f"{suffix}"
        )
    if response.status_code >= 400:
        detail = _extract_safe_http_error_detail(response, api_key)
        suffix = f": {detail}" if detail else ""
        raise LLMAPIError(
            f"API LLM mengembalikan status error HTTP {response.status_code}{suffix}"
        )

    try:
        data = response.json()
    except ValueError as exc:
        raise LLMAPIError("Respons dari API LLM tidak berformat JSON yang valid.") from exc

    if not isinstance(data, dict):
        raise LLMAPIError("Struktur respons API LLM harus berupa objek JSON.")

    return data


def extract_message_content(api_response: dict[str, Any]) -> str:
    """Mengambil teks keluaran model dari struktur respons Chat Completions."""
    if not isinstance(api_response, dict):
        raise ResponseValidationError("Respons API harus berupa dictionary.")

    choices = api_response.get("choices")
    if not isinstance(choices, list) or not choices:
        raise ResponseValidationError(
            "Respons API tidak lengkap: field 'choices' kosong atau tidak tersedia."
        )

    first_choice = choices[0]
    if not isinstance(first_choice, dict):
        raise ResponseValidationError(
            "Respons API tidak valid: elemen 'choices[0]' bukan objek."
        )

    message = first_choice.get("message")
    if not isinstance(message, dict):
        raise ResponseValidationError(
            "Respons API tidak lengkap: field 'message' tidak ditemukan."
        )

    content = message.get("content")
    if not isinstance(content, str) or not content.strip():
        raise ResponseValidationError(
            "Keluaran teks dari model kosong atau bukan bertipe string."
        )

    return content


def parse_and_validate_output(raw_text: str) -> dict[str, str]:
    """Mendekode keluaran JSON model dan memvalidasi skema empat atribut wajib."""
    if not isinstance(raw_text, str) or not raw_text.strip():
        raise ResponseValidationError("Teks keluaran model kosong.")

    try:
        decoded = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ResponseValidationError(
            "Keluaran model bukan JSON murni yang valid (kemungkinan mengandung teks tambahan atau Markdown fence)."
        ) from exc

    if not isinstance(decoded, dict):
        raise ResponseValidationError(
            "Keluaran JSON model harus berupa objek JSON (dictionary), bukan tipe lain."
        )

    missing_keys = [key for key in REQUIRED_KEYS if key not in decoded]
    extra_keys = [key for key in decoded if key not in REQUIRED_KEYS]
    if missing_keys or extra_keys:
        details: list[str] = []
        if missing_keys:
            details.append(f"kunci kurang: {', '.join(missing_keys)}")
        if extra_keys:
            details.append(f"kunci di luar skema: {', '.join(extra_keys)}")
        raise ResponseValidationError(
            f"Skema JSON tidak sesuai ({'; '.join(details)})."
        )

    validated: dict[str, str] = {}
    for key in REQUIRED_KEYS:
        value = decoded[key]
        if value is None:
            validated[key] = FALLBACK_VALUE
        elif isinstance(value, str):
            stripped = value.strip()
            validated[key] = stripped if stripped else FALLBACK_VALUE
        else:
            raise ResponseValidationError(
                f"Nilai atribut '{key}' harus berupa string, bukan {type(value).__name__}."
            )

    return validated


def ekstraksi_catatan(catatan: str) -> dict[str, str]:
    """Mengekstrak ringkasan catatan harian magang/kerja paruh waktu via API LLM.

    Args:
        catatan: Teks bebas catatan harian yang ingin diringkas.

    Returns:
        Dictionary dengan empat kunci wajib: ``aktivitas_utama``,
        ``hambatan_ditemui``, ``rencana_berikutnya``, dan
        ``perlu_bantuan_pembimbing``.

    Raises:
        TypeError: Jika ``catatan`` bukan bertipe string.
        ValueError: Jika ``catatan`` kosong atau hanya berisi spasi.
        ConfigurationError: Jika konfigurasi environment/API key tidak valid.
        LLMAPIError: Jika pemanggilan API LLM gagal atau timeout.
        ResponseValidationError: Jika respons model tidak sesuai skema JSON wajib.
    """
    cleaned_note = _validate_note_input(catatan)
    config = load_llm_config()
    messages = build_messages(cleaned_note)
    api_response = call_llm_api(messages, config)
    raw_content = extract_message_content(api_response)
    return parse_and_validate_output(raw_content)


def read_multiline_input(input_fn: Callable[[str], str] = input) -> str:
    """Membaca masukan catatan multi-baris dari terminal secara interaktif."""
    print("Masukkan catatan harian magang / kerja paruh waktu Anda.")
    print("(Tekan Enter pada baris kosong atau ketik END di baris baru untuk memproses)")
    lines: list[str] = []

    while True:
        try:
            prompt = "> " if not lines else "... "
            line = input_fn(prompt)
        except EOFError:
            break

        stripped = line.strip()
        if stripped.upper() == "END":
            break
        if stripped == "" and lines:
            break
        if stripped == "" and not lines:
            continue
        lines.append(line)

    return "\n".join(lines).strip()


def main() -> int:
    """Menjalankan antarmuka CLI interaktif untuk pengujian di terminal."""
    print("=== Ekstraksi Ringkasan Catatan Harian Magang (Sprint 1) ===")
    try:
        load_llm_config()
    except ConfigurationError as exc:
        print(f"\n[Kesalahan Konfigurasi] {exc}", file=sys.stderr)
        return 1

    catatan = read_multiline_input()
    if not catatan:
        print(
            "\n[Kesalahan Input] Catatan harian tidak boleh kosong.",
            file=sys.stderr,
        )
        return 1

    print("\nMemproses catatan melalui API LLM...")
    try:
        hasil = ekstraksi_catatan(catatan)
    except (CoreError, ValueError, TypeError) as exc:
        print(f"\n[Gagal Memproses] {exc}", file=sys.stderr)
        return 1

    print("\nHasil Ekstraksi (JSON Valid):")
    print(json.dumps(hasil, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
