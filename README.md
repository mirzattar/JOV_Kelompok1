# Smart Lift & Navigation Assistant

* By: JOV_Kelompok1

Aplikasi Smart Lift Assistant ini adalah sebuah aplikasi web berbasis Streamlit yang memudahkan pacilians untuk memilih antara menggunakan lift atau naik tangga sesuai metrik kepadatan berdasarkan jadwal dan waktu tempuh.

Aplikasi ini tidak memiliki dependency luar selain `streamlit`, menjadikannya cukup ringan untuk dijalankan.

## Getting Started

* Minimum Python version: `3.14` (tested)

Jalankan:

```shell
streamlit run main.py
```

untuk memulai aplikasi.

## Development

Entrypoint Streamlit dari [`main.py`](./main.py), kode utama berada di [`/src`](./src/).

* [`classes.py`](./src/classes.py) berisi definisi kelas untuk dipakai dalam program
* [`data.py`](./src/data.py) berisi data mentah yang sudah di-instantiate menggunakan kelas dari `classes.py`
* [`engine.py`](./src/engine.py) berisi kelas `Engine` yang menjadi driver komputasi utama dari aplikasi
* [`strings.py`](./src/strings.py) berisi konstanta string untuk dipakai dalam aplikasi
* [`ui.py`](./src/ui.py) berisi kode untuk UI menggunakan Streamlit

Gunakan `uv` sebagai package manager. Untuk generate [`requirements.txt`](requirements.txt), jalankan `python scripts/sync-deps.py`.
