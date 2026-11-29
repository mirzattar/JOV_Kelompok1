import dataclasses

from classes import Lantai, Lift, Waktu


@dataclasses.dataclass
class Engine:
    """
    Mesin penghitung
    """

    waktu: Waktu
    """Waktu sekarang"""

    lantai: list[Lantai]
    """Daftar lantai"""

    lift: dict[str, Lift]
    """Daftar lift. Dibagi menjadi nama-nama lift"""

    def hitung_tempuh_tangga(self, f: Lantai, t: Lantai) -> float:
        """Hitung waktu tempuh yang akan dijalani jika melewati tangga. Menerima asal dan tujuan lantai manapun.

        Args:
            f (Lantai): Lantai asal
            t (Lantai): Lantai tujuan

        Returns:
            float: Waktu tempuh (dalam detik)
        """
        return abs(t.nth - f.nth) * Lantai.stair_delay

    def hitung_tempuh_lift(self, lift: Lift, f: Lantai, t: Lantai) -> float:
        """Hitung waktu tempuh yang akan dijalani jika melewati lift. Menerima lift, asal lantai, dan tujuan lantai manapun.

        Args:
            lift (Lift): Lift yang akan dinaiki
            f (Lantai): Lantai asal
            t (Lantai): Lantai tujuan

        Returns:
            float: Waktu tempuh (dalam detik)
        """
        WAKTU_JALAN: float = 30
        # TODO: selesaikan ini
        # return WAKTU_JALAN + Lift.travel_delay
