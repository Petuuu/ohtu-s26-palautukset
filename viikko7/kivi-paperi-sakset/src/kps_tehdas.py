from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly
from tuomari import Tuomari
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu


def luo_peli(vastaus):
    if vastaus.endswith("a"):
        return KPSPelaajaVsPelaaja(Tuomari())
    if vastaus.endswith("b"):
        return KPSTekoaly(Tuomari(), Tekoaly())
    if vastaus.endswith("c"):
        return KPSParempiTekoaly(Tuomari(), TekoalyParannettu(10))

    return None
