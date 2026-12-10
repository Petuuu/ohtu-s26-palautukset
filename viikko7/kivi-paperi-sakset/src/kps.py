class KPS:
    def __init__(self, tuomari):
        self.tuomari = tuomari

    def pelaa(self):

        ekan_siirto = self._eka_siirto()
        tokan_siirto = self._toka_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(self.tuomari)

            ekan_siirto = self._eka_siirto()
            tokan_siirto = self._toka_siirto(ekan_siirto)

        print("Kiitos!")
        print(self.tuomari)

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"

    def _eka_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toka_siirto(self, _):
        raise Exception("Tämä metodi pitää korvata aliluokassa")
