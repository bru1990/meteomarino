from Spot import Spot
import psycopg2
from MeteoDatabase import MeteoDatabase
from config import DB_CONFIG

# # 1. Apri la connessione al database
# conn = psycopg2.connect(dbname="postgres", user="postgres", password="TeddyMerda", host="localhost")

# # 2. Istanzia la classe (qui la classe "parte" e fa la ricerca)
# # Quando scrivi questa riga, il metodo __init__ chiama automaticamente _trova_boa_piu_vicina
#  # mio_spot = Spot("Rimini Porto", "Rimini", conn)
#  # In creo_spot.py, cambia questa riga:
# mio_spot = Spot("Rimini Porto", conn) # Rimuovi il parametro "Rimini" (città)
# # 3. Ora lo spot ha dentro la sua boa!
# if mio_spot.boa_id:
#     print(f"Lo spot {mio_spot.nome_spot} usa la boa: {mio_spot.boa_id}")
# else:
#     print("Boa non trovata per questo spot.")
# Lista dei tuoi spot da popolare
# Mappa: { "Nome Spot": "Città di riferimento" }
configurazione_spot = {
    "Rimini Porto": "Rimini",
    "Rimini Spiaggia": "Rimini",
    "Cesenatico Levante": "Cesenatico",
    "Cesenatico Ponente": "Cesenatico",
    "Punta Marina Sud": "Ravenna",
    "La Nave": "Ancona"
}

# Istanzi il database
db = MeteoDatabase(DB_CONFIG)

for nome_spot, citta in configurazione_spot.items():
    print(f"Sto popolando {nome_spot} associato a {citta}...")
    try:
        db.popola_spot_automatico(nome_spot, citta)
        print(f"OK: {nome_spot} salvato.")
    except Exception as e:
        print(f"ERRORE CRITICO su {nome_spot}: {e}") # Stampa l'errore reale!

