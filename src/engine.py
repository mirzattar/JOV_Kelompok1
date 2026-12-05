import dataclasses

from .classes import Lantai, Lift, Waktu

# Penalti kepadatan maksimal = 5 menit (300 detik) saat lift 100% penuh
PENALTI_KEPADATAN_MAKS: float = 300

# Batas kepadatan "semua lift penuh" dan jarak lantai yang masih masuk akal untuk tangga
BATAS_PENUH: float = 85
BATAS_LANTAI_TANGGA: int = 2

@dataclasses.dataclass
class Saran:
    """Hasil keputusan yang siap ditampilkan di UI"""

    jenis: str
    """"sudah" | "lift" | "tangga" """

    pesan: str
    """Kalimat utama, contoh: "Aman naik lift" """

    detail: str
    """Kalimat penjelas berisi perbandingan waktu"""

    waktu_lift: float
    """Waktu lift (detik)"""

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
            kepadatan (float): Kepadatan lift saat ini, 0-100 (%)
        Returns:
            float: Waktu tempuh (detik)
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
        
    def beri_saran(self, lift: Lift, f: Lantai, t: Lantai, kepadatan: float) -> Saran:
        """Ubah hasil hitungan jadi kalimat saran untuk pengguna.

        Returns:
            Saran: jenis ("sudah"/"lift"/"tangga"), pesan utama, dan detail waktu
        """
        w_lift = self.hitung_tempuh_lift(lift, f, t, kepadatan)
        w_tangga = self.hitung_tempuh_tangga(f, t)

        if f.nth == t.nth:
            return Saran("sudah", "Anda sudah berada di lantai tujuan", "Tidak perlu naik lift atau tangga.", w_lift, w_tangga)

        arah = "naik" if t.nth > f.nth else "turun"
        menit_lift, menit_tangga = w_lift / 60, w_tangga / 60

        if self.hitung_sepadan_lift(lift, f, t, kepadatan):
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
            f"Tangga ~{menit_tangga:.1f} menit, lift diperkirakan ~{menit_lift:.1f} menit ({kepadatan:.0f}% terisi).",
            w_lift,
            w_tangga,
        )