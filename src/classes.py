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

    stair_delay: ClassVar[float] = 45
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

    flow_trend: float = dataclasses.field(init=False)
    """Tren naik/turun"""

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

    travel_delay: ClassVar[float] = 90
    """Jeda antar-lantai (detik)"""

    floors: list[Lantai] = dataclasses.field(repr=False, compare=False)
    """Lantai-lantai yang bisa diakses oleh lift"""

    def __post_init__(self) -> None:
        self.floors.sort(key=attrgetter("nth"))


@dataclasses.dataclass
class Waktu:
    time: datetime.time
    flow_in_mod: float
    flow_out_mod: float
