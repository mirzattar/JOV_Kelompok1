import datetime
from enum import Enum

from .classes import Waktu

# 1. Data Lantai, Ruangan, dan Bobot Keramaian Dasar (skala 1.0 = normal, >1.0 = lebih ramai)
DATA_LANTAI = {
    "Lantai D": {
        "ruangan": ["Kantin", "Sarapan", "Tomoro Coffee", "Musholah Wanita", "Ruang Satpam & Layanan Lost and Found", "Tempat Sekre (Sekretariat Ormawa/UKM)", "Tempat Aktivasi Kartu KTM", "Akses Parkiran Motor dan Mobil"],
        "karakteristik": "Pusat aktivitas non-kelas, parkir, ibadah, dan layanan mahasiswa; sangat padat di jam pagi (jam masuk kelas), pergantian kelas, dan istirahat siang.",
        "bobot_keramaian": 1.6,
        "bisa_tangga_darurat_mudah": True
    },
    "Lantai 1": {
        "ruangan": ["Laboratorium Komputer", "Student Lounge (STULO)", "Ruang Kelas Reguler", "Mushola Laki-Laki", "Ruang Badan Eksekutif Mahasiswa Fasilkom (BEM)", "Ruang RISTEK"],
        "karakteristik": "Area kelas reguler, praktikum lab, tempat kumpul mahasiswa (STULO), sekretariat BEM & RISTEK, serta mushola laki-laki; ramai menjelang waktu sholat, pergantian jam kelas, dan istirahat siang.",
        "bobot_keramaian": 1.4,
        "bisa_tangga_darurat_mudah": True
    },
    "Lantai 2": {
        "ruangan": ["Ruang Kelas Reguler", "Auditorium Indro Suwardi"],
        "karakteristik": "Padat pada saat pergantian jadwal kuliah.",
        "bobot_keramaian": 1.2,
        "bisa_tangga_darurat_mudah": True
    },
    "Lantai 3": {
        "ruangan": ["Ruang Kelas Reguler"],
        "karakteristik": "Padat pada saat pergantian jadwal kuliah.",
        "bobot_keramaian": 1.1,
        "bisa_tangga_darurat_mudah": False
    },
    "Lantai 4": {
        "ruangan": ["Ruang Dosen (Lantai Khusus Dosen)"],
        "karakteristik": "Cenderung stabil; tidak ramai / padat",
        "bobot_keramaian": 1.0,
        "bisa_tangga_darurat_mudah": False
    },
    "Lantai 5": {
        "ruangan": ["Ruang Kelas Reguler", "Student Lounge Indoor (STURO)", "Tokopedia AI Center", "Ruang Dosen", "Ruang Lab Riset VII", "Ruang Rapat Besar", "Ruang Lab Riset VI", "Ruang Lab Riset I", "Ruang Fun Programming Club"],
        "karakteristik": "Ramai saat sesi kelas siang dan sore serta jam makan siang 12.00 - 13.00.",
        "bobot_keramaian": 1.0,
        "bisa_tangga_darurat_mudah": False
    },
    "Lantai 6": {
        "ruangan": ["Ruang Kelas Reguler", "Ruang Dosen", "Ruang Rapat", "Ruang Sidang"],
        "karakteristik": "  Padat untuk jam pagi dan sebagai lantai peralihan untuk ke lantai 7.",
        "bobot_keramaian": 0.9,
        "bisa_tangga_darurat_mudah": False
    },
    "Lantai 7": {
        "ruangan": ["Auditorium Utama Lantai 7", "Ruang Kelas KKI", "Ruang Kelas Reguler", "Student Lounge KKI"],
        "karakteristik": "Lengang di hari biasa, namun di hari tertenu akan ramai saat paginya untuk kelas jurusan Sistem Informasi .",
        "bobot_keramaian": 0.8,
        "bisa_tangga_darurat_mudah": False
    }
}

# 2. Detail Spesifikasi & Lokasi Lift (A, B, C, D)
LIFT_INFO = {"Lift A": {"lokasi": "Sayap Kiri (Dekat Lobi Utama)", "kapasitas_maksimal": 15, "lantai_dilayani": ["Lantai D", "Lantai 1", "Lantai 2", "Lantai 3", "Lantai 4", "Lantai 5", "Lantai 6", "Lantai 7"], "kecepatan_detik_per_lantai": 4}, "Lift B": {"lokasi": "Sayap Kiri (Sebelah Lift A)", "kapasitas_maksimal": 15, "lantai_dilayani": ["Lantai D", "Lantai 1", "Lantai 2", "Lantai 3", "Lantai 4", "Lantai 5", "Lantai 6", "Lantai 7"], "kecepatan_detik_per_lantai": 4}, "Lift C": {"lokasi": "Sayap Kanan (Dekat Kantin / Tangga Utama)", "kapasitas_maksimal": 12, "lantai_dilayani": ["Lantai D", "Lantai 2", "Lantai 4", "Lantai 6"], "kecepatan_detik_per_lantai": 3.5}, "Lift D": {"lokasi": "Sayap Kanan (Sebelah Lift C)", "kapasitas_maksimal": 12, "lantai_dilayani": ["Lantai D", "Lantai 1", "Lantai 3", "Lantai 5", "Lantai 7"], "kecepatan_detik_per_lantai": 3.5}}

# Backward compatibility untuk variabel lama
LIFT_LOCATIONS = {nama: info["lokasi"] for nama, info in LIFT_INFO.items()}

# 3. Jadwal Masuk Kelas & Peralihan Makan Siang
# Format: (jam_mulai, menit_mulai, jam_selesai, menit_selesai, faktor_pengali, keterangan)
JADWAL_KEPADATAN = [
    (7, 40, 8, 10, 1.8, "Jam Masuk Kelas Sesi 08.00 (Sangat Padat)"),
    (8, 45, 9, 10, 1.5, "Peralihan & Masuk Kelas Sesi 09.00"),
    (9, 45, 10, 10, 1.6, "Peralihan & Masuk Kelas Sesi 10.00"),
    (10, 45, 11, 10, 1.5, "Peralihan & Masuk Kelas Sesi 11.00"),
    (11, 40, 12, 0, 1.9, "Peralihan Kelas 11.40 ke Jam Istirahat (Arus Turun Membludak)"),
    (12, 0, 13, 0, 2.0, "Puncak Jam Makan Siang & Istirahat"),
]


class JADWAL(Enum):
    MASUK_KELAS = Waktu(
        start_time=datetime.time(JADWAL_KEPADATAN[0][0], JADWAL_KEPADATAN[0][1]), end_time=datetime.time(JADWAL_KEPADATAN[0][2], JADWAL_KEPADATAN[0][3]), flow_mod=JADWAL_KEPADATAN[0][4],
        desc=JADWAL_KEPADATAN[0][5]
    )
    SESI_0900 = Waktu(
        start_time=datetime.time(JADWAL_KEPADATAN[1][0], JADWAL_KEPADATAN[1][1]), end_time=datetime.time(JADWAL_KEPADATAN[1][2], JADWAL_KEPADATAN[1][3]), flow_mod=JADWAL_KEPADATAN[1][4],
        desc=JADWAL_KEPADATAN[1][5]
    )
    SESI_1000 = Waktu(
        start_time=datetime.time(JADWAL_KEPADATAN[2][0], JADWAL_KEPADATAN[2][1]), end_time=datetime.time(JADWAL_KEPADATAN[2][2], JADWAL_KEPADATAN[2][3]), flow_mod=JADWAL_KEPADATAN[2][4],
        desc=JADWAL_KEPADATAN[2][5]
    )
    SESI_1100 = Waktu(
        start_time=datetime.time(JADWAL_KEPADATAN[3][0], JADWAL_KEPADATAN[3][1]), end_time=datetime.time(JADWAL_KEPADATAN[3][2], JADWAL_KEPADATAN[3][3]), flow_mod=JADWAL_KEPADATAN[3][4],
        desc=JADWAL_KEPADATAN[3][5]
    )
    PERALIHAN_SIANG = Waktu(
        start_time=datetime.time(JADWAL_KEPADATAN[4][0], JADWAL_KEPADATAN[4][1]),
        end_time=datetime.time(JADWAL_KEPADATAN[4][2], JADWAL_KEPADATAN[4][3]), flow_mod=JADWAL_KEPADATAN[4][4],
        desc=JADWAL_KEPADATAN[4][5]
    )
    PUNCAK_SIANG = Waktu(
        start_time=datetime.time(JADWAL_KEPADATAN[5][0], JADWAL_KEPADATAN[5][1]), end_time=datetime.time(JADWAL_KEPADATAN[5][2], JADWAL_KEPADATAN[5][3]), flow_mod=JADWAL_KEPADATAN[5][4],
        desc=JADWAL_KEPADATAN[5][5]
    )
