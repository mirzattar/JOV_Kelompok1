
# DATA INFORMASI LANTAI
DATA_LANTAI = {
    "D": {
        "nama": "Lantai D",
        "ruangan": ["Kantin", "Kantor Administrasi"],
        "karakteristik": "Titik keberangkatan dengan kepadatan tinggi."
    },
    "1": {
        "nama": "Lantai 1",
        "ruangan": [
            "Laboratorium Komputer",
            "Musholla",
            "Student Lounge",
            "Ruang Kelas"
        ],
        "karakteristik": "Titik pertukaran penumpang yang tinggi."
    },
    "2": {
        "nama": "Lantai 2",
        "ruangan": ["Ruang Kelas", "Auditorium Indro Suwardi"],
        "karakteristik": "Banyak penumpang turun."
    },
    "3": {
        "nama": "Lantai 3",
        "ruangan": ["Ruang Kelas"],
        "karakteristik": "Banyak penumpang turun."
    },
    "4": {
        "nama": "Lantai 4",
        "ruangan": ["Lantai Khusus Dosen"],
        "karakteristik": "Transit menengah dengan sedikit pergerakan mahasiswa."
    },
    "5": {
        "nama": "Lantai 5",
        "ruangan": [
            "Student Lounge",
            "Tokopedia AI Center",
            "Ruangan Dosen",
            "Ruang Kelas"
        ],
        "karakteristik": "Lift umumnya mulai lengang."
    },
    "6": {
        "nama": "Lantai 6",
        "ruangan": ["Ruang Kelas"],
        "karakteristik": "Mayoritas slot lift sudah kosong."
    },
    "7": {
        "nama": "Lantai 7",
        "ruangan": [
            "Ruang Kelas",
            "Ruang Kelas KKI",
            "Auditorium Lantai 7"
        ],
        "karakteristik": "Relatif padat dan slot lift mulai penuh."
    }
}


# DATA INFORMASI LIFT
LIFT_LOCATIONS = {
    "A": {
        "lokasi": "Lobi Depan Utama",
        "jarak_meter": 4,
        "jenis": "Dual carriage"
    },
    "B": {
        "lokasi": "Lobi Kantin",
        "jarak_meter": 7,
        "jenis": "Dual carriage"
    },
    "C": {
        "lokasi": "Lobi Kantin (dalam stairwell)",
        "jarak_meter": 6.8,
        "jenis": "Single carriage"
    },
    "D": {
        "lokasi": "Lobi Kantin depan kamar mandi",
        "jarak_meter": 10,
        "jenis": "Single carriage"
    }
}


# MENENTUKAN STATUS KEPADATAN LIFT
def get_status_kepadatan(kapasitas):
    if kapasitas < 70:
        return "BISA MASUK"

    elif kapasitas < 90:
        return "HAMPIR PENUH"

    else:
        return "NUMPUK PARAH"
