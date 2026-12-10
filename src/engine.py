import dataclasses
from typing import Literal

from .classes import Lantai, Lift, Waktu


@dataclasses.dataclass
class Saran:
    """Hasil keputusan yang siap ditampilkan di UI"""

    jenis: Literal["sudah", "lift", "tangga", "lift_tidak_tersedia"]
    """Jenis saran"""

    pesan: str
    """Kalimat utama, contoh: "Aman naik lift" """

    detail: str
    """Kalimat penjelas berisi perbandingan waktu"""

    waktu_lift: float | None
    """Waktu lift (detik), None jika lift tidak melayani rute"""

    waktu_tangga: float
    """Waktu tangga (detik)"""

@dataclasses.dataclass
class Engine:
    """
    Mesin penghitung
    """

    waktu: Waktu
    """Waktu sekarang"""

    lantai: list[Lantai]
    """Daftar lantai"""

    lifts: list[Lift]
    """Daftar lift"""

    def hitung_tempuh_tangga(self, f: Lantai, t: Lantai) -> float:
        """T_tangga = |lantai tujuan - lantai asal| x 0.75 menit (45 detik per lantai).

        Returns:
            float: Waktu tempuh (detik)
        """
        return abs(t.nth - f.nth) * Lantai.stair_delay

    def hitung_tempuh_lift(self, lift: Lift, f: Lantai, t: Lantai) -> float:
        """Hitung waktu tunggu berbobot jadwal ditambah waktu perjalanan.

        Args:
            lift (Lift): Lift yang akan dinaiki
            f (Lantai): Lantai asal
            t (Lantai): Lantai tujuan
        Returns:
            float: Waktu tempuh (detik)
        """
        # if not self._lift_serves_route(lift, f, t):
        #     raise ValueError(f"{lift.name} tidak melayani lantai asal dan tujuan.")

        waktu_tunggu = Lift.travel_delay * self.waktu.flow_mod
        waktu_perjalanan = abs(t.nth - f.nth) * lift.speed_per_floor
        return waktu_tunggu + waktu_perjalanan

    @staticmethod
    def _lift_serves_floor(lift: Lift, floor: Lantai) -> bool:
        return any(floor is served_floor for served_floor in lift.floors)

    def _lift_serves_route(self, lift: Lift, f: Lantai, t: Lantai) -> bool:
        return self._lift_serves_floor(lift, f) or self._lift_serves_floor(lift, t)

    def hitung_sepadan_lift(self, lift: Lift, f: Lantai, t: Lantai) -> bool:
        """True jika naik lift lebih layak daripada tangga."""
        if f.nth == t.nth:
            return False  # sudah di lantai tujuan
        # if not self._lift_serves_route(lift, f, t):
        #     return False

        if f.nth - 1 == t.nth or f.nth + 1 == t.nth:
            return False

        tempuh_lift = self.hitung_tempuh_lift(lift, f, t)
        tempuh_tangga = self.hitung_tempuh_tangga(f, t)
        return tempuh_lift < tempuh_tangga

    def beri_saran(self, lift: Lift, f: Lantai, t: Lantai) -> Saran:
        """Ubah hasil hitungan jadi kalimat saran untuk pengguna.

        Returns:
            Saran: jenis ("sudah"/"lift"/"tangga"), pesan utama, dan detail waktu
        """
        w_tangga = self.hitung_tempuh_tangga(f, t)

        if f.nth == t.nth:
            return Saran("sudah", "Anda sudah berada di lantai tujuan", "Tidak perlu naik lift atau tangga.", 0.0, 0.0)

        w_lift = self.hitung_tempuh_lift(lift, f, t)
        arah = "naik" if t.nth > f.nth else "turun"
        menit_lift, menit_tangga = w_lift / 60, w_tangga / 60

        if self.hitung_sepadan_lift(lift, f, t):
            return Saran(
                "lift",
                "Aman naik lift",
                f"Lift ~{menit_lift:.1f} menit, lebih cepat dari tangga (~{menit_tangga:.1f} menit).",
                w_lift,
                w_tangga,
            )
        return Saran(
            "tangga",
            f"Sebaiknya kamu {arah} tangga",
            f"Tangga ~{menit_tangga:.1f} menit, lift diperkirakan ~{menit_lift:.1f} menit.",
            w_lift,
            w_tangga,
        )
