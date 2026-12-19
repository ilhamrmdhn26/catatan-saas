# Catatan SaaS (Tugas-13 Komputasi Awan)

Aplikasi catatan sederhana (Flask + HTML/JS) yang menerapkan tiga faktor Twelve-Factor App.

## Menjalankan
```
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # lalu sesuaikan isinya
python app.py
```
Buka http://localhost:5000

## Penerapan
1. **Codebase**: satu repo Git, banyak deploy (dev/staging/prod dari repo yang sama).
2. **Dependencies**: dideklarasikan di `requirements.txt` (versi dipin) dan diisolasi dengan `venv`.
3. **Config**: dibaca dari environment variables lewat `config.py`; `.env` tidak masuk Git, hanya `.env.example`.
