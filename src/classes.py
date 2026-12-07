from __future__ import annotations

import dataclasses
import datetime
from operator import attrgetter
from typing import ClassVar


@dataclasses.dataclass
class Lantai:
    """
    Class yang mendeskripsikan Lantai
    """

    nth: int
    """Lantai ke-berapa? (n-th floor)"""

    stair_delay: ClassVar[float] = 30
    """Waktu tempuh antar-lantai (detik)"""

    _flow_in: float
    """Jumlah orang masuk (hidden field)"""

    @property
    def flow_in(self):
        """Jumlah orang masuk"""
        return self._flow_in

    @flow_in.setter
    def flow_in(self, value: float) -> None:
        if value <0:
            raise ValueError("Jumlah orang masuk harus positif!")
        self._flow_in = value  # simpan nilai baru dulu
        self.__update_flow_trend()  # baru itung ulang tren

    _flow_out: float
    """Jumlah orang keluar"""

    @property
    def flow_out(self):
        """Jumlah orang keluar"""
        return self._flow_out

    @flow_out.setter
    def flow_out(self, value: float) -> None:
        if value < 0:
            raise ValueError("Jumlah orang keluar harus positif!")
        self._flow_out = value  # sebelumnya self.flow_out = value (manggil dirinya sendiri)
        self.__update_flow_trend()

    stair_up: Lantai | None = dataclasses.field(repr=False, compare=False)
    """Tangga naik mengarah ke lantai berapa?"""

    stair_down: Lantai | None = dataclasses.field(repr=False, compare=False)
    """Tangga turun mengarah ke lantai berapa?"""

    lifts: list[Lift] = dataclasses.field(repr=False, compare=False)
    """Lift yang tersedia"""

    flow_trend: float
    """Tren naik/turun"""

    name: str = ""
    """Nama lantai"""

    rooms: list[str] = dataclasses.field(default_factory=list)
    """Ruangan yang tersedia di lantai"""

    characteristics: str = ""
    """Karakteristik keramaian lantai"""

    crowd_weight: float = 1.0
    """Bobot keramaian dasar"""

    emergency_stairs_easy: bool = False
    """Apakah tangga darurat mudah diakses"""

    def __post_init__(self):
        if self.flow_in < 0 or self.flow_out < 0:
            raise ValueError("Jumlah orang masuk/keluar harus positif!")

        self.__update_flow_trend()

    def __update_flow_trend(self) -> None:
        """Hitung tren pergerakan pax"""
        self.flow_trend = self.flow_in - self.flow_out

def validasi_lantai_unik(daftar: list[Lantai]) -> None:
    """Pastikan tidak ada dua lantai dengan nomor yang sama di satu daftar.

    Pengganti daftar global `__floors_already_added`: pengecekan dilakukan
    pada daftar yang sedang dibangun, jadi aman dijalankan ulang oleh Streamlit.
    """
    nomor = [lantai.nth for lantai in daftar]
    kembar = sorted({n for n in nomor if nomor.count(n) > 1})
    if kembar:
        raise ValueError(f"Lantai ini sudah ada: {kembar}")

@dataclasses.dataclass
class Lift:
    """
    Class yang mendeskripsikan Lift
    """

    capacity: int
    """Kapasitas lift (dalam hitungan pax)"""

    travel_delay: ClassVar[float] = 60
    """Waktu tunggu dasar saat faktor jadwal bernilai 1.0 (detik)"""

    floors: list[Lantai] = dataclasses.field(repr=False, compare=False)
    """Lantai-lantai yang bisa diakses oleh lift"""

    name: str = ""
    """Nama lift"""

    location: str = ""
    """Lokasi lift"""

    speed_per_floor: float = 0.0
    """Kecepatan lift dalam detik per lantai"""

    def __post_init__(self) -> None:
        self.floors.sort(key=attrgetter("nth"))


@dataclasses.dataclass
class Waktu:
    start_time: datetime.time
    end_time: datetime.time
    flow_mod: float
    desc: str
