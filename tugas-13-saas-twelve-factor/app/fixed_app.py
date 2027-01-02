"""
Tugas 13 - Versi perbaikan dari bad_app.py sesuai Twelve-Factor App.

"""

import logging
import os
import sys
from urllib.parse import urlsplit

import requests

logger = logging.getLogger("foodgo")


def ambil_env(nama):
    """Baca env var wajib. Gagal dengan pesan jelas jika belum diset."""
    nilai = os.environ.get(nama)
    if not nilai:
        raise RuntimeError(f"Environment variable {nama} belum diset")
    return nilai


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal."""
    response = requests.post(
        ambil_env("PAYMENT_API_URL"),
        headers={"Authorization": f"Bearer {ambil_env('PAYMENT_API_KEY')}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    return response.status_code


def catat_log(pesan):
    """Tulis log ke stdout, sehingga tidak bergantung pada path file lokal."""
    logger.info(pesan)


def main():
    logging.basicConfig(
        stream=sys.stdout,
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    try:
        database_url = ambil_env("DATABASE_URL")
        # Diperiksa sejak awal agar aplikasi tidak baru gagal saat ada pembayaran.
        ambil_env("PAYMENT_API_URL")
        ambil_env("PAYMENT_API_KEY")
    except RuntimeError as error:
        sys.exit(f"Konfigurasi salah: {error}")

    # Hanya host yang ditampilkan, supaya password tidak masuk ke log.
    catat_log(f"Menghubungkan ke database di host: {urlsplit(database_url).hostname}")
    catat_log("Aplikasi dimulai")


if __name__ == "__main__":
    main()
