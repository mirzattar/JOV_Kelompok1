import dataclasses
import datetime
from operator import attrgetter
from typing import ClassVar


@dataclasses.dataclass
class Lantai:
    """
    Class yang mendeskripsikan Lantai
    """

    __floors_already_added: ClassVar[list[int]] = []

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
        self.__update_flow_trend()
        self._flow_in = value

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
        self.__update_flow_trend()
        self.flow_out = value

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

        if self.nth in self.__floors_already_added:
            raise ValueError("Lantai ini sudah ada!")
        self.__floors_already_added.append(self.nth)

        self.__update_flow_trend()

    def __update_flow_trend(self) -> None:
        """Hitung tren pergerakan pax"""
        self.flow_trend = self.flow_in - self.flow_out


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
