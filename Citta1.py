class Citta:
    def __init__(self, nome, latitudine, longitudine):
        # 1. Identificativi e Posizione
        self.nome = nome
        self.coordinate = {
            "lat": latitudine,
            "lon": longitudine
        }
        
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

    def __str__(self):
        """Stringa di riepilogo per un controllo rapido a terminale"""
        return (
            f"=== {self.nome.upper()} ===\n"
            f"Posizione: Lat {self.coordinate['lat']}, Lon {self.coordinate['lon']}\n"
            f"Meteo: Aria {self.temp_aria}°C | Vento {self.vento_intensita} km/h dir {self.vento_direzione}°\n"
            f"Precipitazioni: Pioggia {self.pioggia} mm | Neve {self.neve} cm\n"
            f"Mare: Acqua {self.temp_acqua}°C | Onda {self.altezza_onda}m (Per: {self.periodo_onda}s, Dir: {self.direzione_onda}°)\n"
            f"Sole: Alba {self.alba} | Tramonto {self.tramonto}\n"
        )
    


    
    def scarica_dati(self):
        url_boa = (
            f"https://marine-api.open-meteo.com/v1/marine?latitude={self.lat}&longitude={self.lon}"
            f"&current=wave_height,wave_period,wave_direction,sea_surface_temperature"
        )
        res_b = requests.get(url_boa).json()
        
        if "current" in res_b:
            self.temp_acqua = res_b["current"]["sea_surface_temperature"]
            self.altezza_onda = res_b["current"]["wave_height"]
            self.periodo_onda = res_b["current"]["wave_period"]
            self.direzione_onda = res_b["current"]["wave_direction"]
    # class Citta:
    # def __init__(self, nome, latitudine, longitudine):
    #     self.nome = nome
    #     self.lat = latitudine
    #     self.lon = longitudine
        
    #     # Parametri Atmosferici
    #     self.temp_aria = None
    #     self.vento_intensita = None
    #     self.vento_direzione = None
    #     self.pioggia = None
    #     self.neve = None
        
    #     # Parametri Marini
    #     self.temp_acqua = None
    #     self.altezza_onda = None
    #     self.periodo_onda = None
    #     self.direzione_onda = None
        
    #     # Dati Astronomici
    #     self.alba = None
    #     self.tramonto = None




