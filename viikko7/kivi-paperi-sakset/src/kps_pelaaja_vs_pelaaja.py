from kps import KPS


class KPSPelaajaVsPelaaja(KPS):
    def _toka_siirto(self, _):
        return input("Ensimmäisen pelaajan siirto: ")
