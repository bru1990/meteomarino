from gettext import install
from pickle import NONE
import requests
import json
import psycopg2
from datetime import datetime
import sys
from Citta import Citta

class BoaMarina:
    def __init__(self, nome, latitudine, longitudine):
        self.nome = nome
        self.lat = latitudine
        self.lon = longitudine
        
        self.altezza_onda = None
        self.periodo_onda = None
        self.direzione_onda = None
        self.temp_acqua = None
 



def aggiorna_dati_open_meteo(lista_delle_boe):
   # print("\nConnessione a Open-Meteo in corso...")
   #API BOE 
    for boa in lista_delle_boe:
        # Estraiamo lat e lon in due variabili separate per non far arrabbiare l'URL
        # lat = boa.coordinate["lat"]
        # lon = boa.coordinate["lon"]
       if isinstance(boa, dict):
            lat = boa.get("coordinate", {}).get("lat", boa.get("latitudine"))
            lon = boa.get("coordinate", {}).get("lon", boa.get("longitudine"))
       else:
            lat = getattr(boa, "coordinate", {}).get("lat", getattr(boa, "lat", None))
            lon = getattr(boa, "coordinate", {}).get("lon", getattr(boa, "lon", None)) 
       url = (
            f"https://marine-api.open-meteo.com/v1/marine?"
            f"latitude={lat}&longitude={lon}"
            f"&hourly=wave_height,wave_period,wave_direction"
            f"&timezone=Europe/Rome"
            )
  
       try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                
                # --- SPARK DI CONTROLLO ---
                # Stampiamo il JSON grezzo per vedere cosa arriva davvero dal server
                #print(f"\n--- DEBUG {boa.nome} ---")
                #print(data) 
                # --------------------------

                idx = 0 
                
                # Usiamo .get() per evitare crash se la chiave non esiste
                hourly_data = data.get("hourly", {})
                
                # Assegniamo i dati estraendoli in sicurezza
                boa.altezza_onda = hourly_data.get("wave_height", [None])[idx]
                boa.periodo_onda = hourly_data.get("wave_period", [None])[idx]
                boa.direzione_onda = hourly_data.get("wave_direction", [None])[idx]
                #boa.temp_acqua = hourly_data.get("sea_surface_temperature")[NONE][idx]
                
               # print(f"✅ Elaborata: {boa.nome} -> Altezza: {boa.altezza_onda}")
            else:
                print(f"❌ Errore API per {boa.nome}. Status: {response.status_code}")
       except Exception as e:
            print(f"💥 Errore di connessione per {boa.nome}: {e}")

def gradi_a_direzione(gradi):
    # Gestiamo il caso in cui i dati siano nulli
    if gradi is None:
        return "N/D"
    
    # Suddividiamo il cerchio in 8 settori da 45 gradi
    direzioni = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    
    # Calcoliamo l'indice dividendo per 45
    # (aggiungiamo 22.5 per centrare gli intervalli)
    indice = int((gradi + 22.5) / 45) % 8
    
    return direzioni[indice]
    

   