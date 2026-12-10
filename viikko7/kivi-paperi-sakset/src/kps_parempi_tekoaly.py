from kps import KPS


class KPSParempiTekoaly(KPS):
    def __init__(self, tuomari, tekoaly):
        super().__init__(tuomari)
        self.tekoaly = tekoaly

    def _toka_siirto(self, ekan_siirto):
        tokan_siirto = self.tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {tokan_siirto}")
        self.tekoaly.aseta_siirto(ekan_siirto)

        return tokan_siirto
