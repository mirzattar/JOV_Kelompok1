import dataclasses

from classes import Lantai, Lift, Waktu

# Penalti kepadatan maksimal = 5 menit (300 detik) saat lift 100% penuh
PENALTI_KEPADATAN_MAKS: float = 300

# Batas kepadatan "semua lift penuh" dan jarak lantai yang masih masuk akal untuk tangga
BATAS_PENUH: float = 85
BATAS_LANTAI_TANGGA: int = 2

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
        """T_tangga = |lantai tujuan - lantai asal| x 0.75 menit (45 detik per lantai).

        Returns:
            float: Waktu tempuh (detik)
        """
        return abs(t.nth - f.nth) * Lantai.stair_delay

    def hitung_tempuh_lift(self, lift: Lift, f: Lantai, t: Lantai, kepadatan: float) -> float:
        """T_lift = 1.5 menit + (kepadatan/100 x 5 menit). Waktu jalan ke lift tidak dihitung.

        Args:
            lift (Lift): Lift yang akan dinaiki
            f (Lantai): Lantai asal
            t (Lantai): Lantai tujuan

        Returns:
            float: Waktu tempuh (dalam detik)
        """
        kepadatan = max(0.0, min(100.0, kepadatan))
        return Lift.travel_delay + (kepadatan / 100) * PENALTI_KEPADATAN_MAKS

    def hitung_sepadan_lift(self, lift: Lift, f: Lantai, t: Lantai, kepadatan : float) -> bool:
        """True jika naik lift lebih layak daripada tangga."""
        if f.nth == t.nth:
            return False  # sudah di lantai tujuan
        tempuh_lift = self.hitung_tempuh_lift(lift, f, t, kepadatan)
        tempuh_tangga = self.hitung_tempuh_tangga(f, t)
        # lift hampir penuh + jarak dekat -> lebih baik tangga
        if kepadatan >= BATAS_PENUH and abs(t.nth - f.nth) <= BATAS_LANTAI_TANGGA:
            return False
        return tempuh_lift < tempuh_tangga
        
