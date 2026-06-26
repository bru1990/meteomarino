from gettext import install
import requests
import json
import psycopg2
from datetime import datetime
import sys

class Citta:
    def __init__(self, nome, latitudine, longitudine):
        # 1. Identificativi e Posizione
        self.nome = nome
        self.lat = latitudine
        self.lon = longitudine
        # self.coordinate = {
        #     "lat": latitudine,
        #     "lon": longitudine
        # }
        
        # 2. Parametri Atmosferici (Meteo)
        self.temp_aria = None
        self.vento_intensita = None
        self.vento_direzione = None  # In gradi (es. 180° = Sud)
        self.pioggia = None          # In mm
        self.neve = None             # In cm
        
        # 3. Parametri Marini
        self.temp_acqua = None       # Temperatura superficie mare
        self.altezza_onda = None     # In metri
        self.periodo_onda = None     # In secondi
        self.direzione_onda = None   # In gradi
        
        # 4. Dati Astronomici
        self.alba = None             # Stringa orario (es. "05:34")
        self.tramonto = None         # Stringa orario (es. "20:45")

   

    def scarica_dati(self):
        # 1. API METEO GENERALE
        url_meteo = (
            f"https://api.open-meteo.com/v1/forecast?latitude={self.lat}&longitude={self.lon}"
            f"&current=temperature_2m,rain,snowfall,wind_speed_10m,wind_direction_10m"
            f"&daily=sunrise,sunset&timezone=auto"
        )
        res_m = requests.get(url_meteo).json()
        
        self.temp_aria = res_m["current"]["temperature_2m"]
        self.pioggia = res_m["current"]["rain"]
        self.neve = res_m["current"]["snowfall"]
        self.vento_intensita = res_m["current"]["wind_speed_10m"]
        self.vento_direzione = res_m["current"]["wind_direction_10m"]
        self.alba = res_m["daily"]["sunrise"][0].split("T")[1]
        self.tramonto = res_m["daily"]["sunset"][0].split("T")[1]

        # 2. API METEO MARINO
        url_marino = (
            f"https://marine-api.open-meteo.com/v1/marine?latitude={self.lat}&longitude={self.lon}"
            f"&current=wave_height,wave_period,wave_direction,sea_surface_temperature"
        )
        res_mar = requests.get(url_marino).json()
        
        if "current" in res_mar:
            self.temp_acqua = res_mar["current"]["sea_surface_temperature"]
            self.altezza_onda = res_mar["current"]["wave_height"]
            self.periodo_onda = res_mar["current"]["wave_period"]
            self.direzione_onda = res_mar["current"]["wave_direction"]

    
   




