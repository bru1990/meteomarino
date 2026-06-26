import datetime
import streamlit as st
import pandas as pd
from MeteoDatabase import MeteoDatabase
import psycopg2
from config import DB_CONFIG
from StampaReport import stampa_report_strutturato, stampa_report_strutturato1
from Citta import Citta
from Boa import BoaMarina, gradi_a_direzione
from datetime import datetime
from Spot import Spot 
import psycopg2



st.set_page_config(
    page_title="MeteoMarino Dashboard",
    page_icon="🌊",
    layout="wide" # Usa tutto lo spazio disponibile
)

st.title("🌊 MeteoMarino: Monitoraggio Costa e Boe")
# Crea la connessione al DB
db = MeteoDatabase(DB_CONFIG)
st.header("📍 Seleziona uno Spot")
# 1. Recupero lista spot dal database 
try:
    conn = psycopg2.connect(**DB_CONFIG)
    # Query per prendere tutti i nomi degli spot inseriti
    query_spots = "SELECT nome_spot FROM dettagli_spot ORDER BY nome_spot ASC;"
    df_spots = pd.read_sql(query_spots, conn)
    lista_spots = df_spots['nome_spot'].tolist()
    conn.close()
    
    # 2. Menu a tendina
    selected_spot = st.selectbox("Scegli uno spot dalla lista:", [""] + lista_spots)

    # 3. Se uno spot è selezionato, mostriamo i suoi dettagli specifici
    if selected_spot:
        st.success(f"Hai selezionato: {selected_spot}")
        
        # Recuperiamo i dettagli dello spot specifico
        conn = psycopg2.connect(**DB_CONFIG)
        query_dettagli = """
            SELECT ds.*, c.nome as citta_nome, b.nome as boa_nome 
            FROM dettagli_spot ds
            JOIN anagrafica_citta c ON ds.citta_id = c.id
            JOIN boe b ON ds.id_boa_riferimento = b.id
            WHERE ds.nome_spot = %s;
        """
        df_dettagli = pd.read_sql(query_dettagli, conn, params=(selected_spot,))
        conn.close()
        
        # Visualizzazione rapida dei dati dello spot
    if not df_dettagli.empty:
        dati = df_dettagli.iloc[0]
        col_a,col_b,col_c,col_d = st.columns(4)
        onda= float(dati['direzione_onda'] )
        onda_cardinale = gradi_a_direzione(onda)
        vento= float(dati['vento_direzione'])
        vento_cardinale = gradi_a_direzione(vento)
        col_a.metric("Vento Intensità", f"{dati['vento_intensita']} nodi")
        col_b.metric("Altezza Onda", f"{dati['altezza_onda']} m")
        col_c.metric("Direzione Onda", onda_cardinale)
        col_d.metric("Vento Direzione", vento_cardinale)
        st.write(f"**Boa di riferimento:** {dati['boa_nome']}")
        st.write(f"**Città associata:** {dati['citta_nome']}")
        
        with st.expander(f"⚓ Dati Tecnici Boa: {dati['boa_nome']}"):
        # Qui esponiamo i dati tecnici della boa
         cols = st.columns(5)
         cols[0].metric("Altezza Onda", f"{dati['altezza_onda']} m")
         cols[1].metric("Direzione Vento", str(gradi_a_direzione(float(dati['vento_direzione']))))
         cols[2].metric("Intensità Vento", f"{dati['vento_intensita']} nodi")
         cols[3].metric("Temp. Acqua", "19°C") # Sostituisci con il campo DB reale
         cols[4].metric("Temp. Aria", "28°C") # Sostituisci con il campo DB real
except Exception as e:
 st.info("In attesa di dati meteo aggiornati...")
def get_tutti_i_dati():
    conn = psycopg2.connect(**DB_CONFIG)
    
    # Eseguiamo due query separate per le due tabelle
    df_citta = pd.read_sql("SELECT * FROM m_citta ORDER BY data_rilevamento DESC LIMIT 10;", conn)
    df_boe = pd.read_sql("SELECT * FROM boe ORDER BY data_rilevamento DESC LIMIT 10;", conn)
    
    conn.close()
    return df_citta, df_boe

# E nella visualizzazione li richiami così:
df_citta, df_boe = get_tutti_i_dati()
with st.expander("📊 Visualizza dati grezzi (Città e Boe)"):
# Ora puoi usare entrambi i dataframe!
 col1, col2 = st.columns(2)
 with col1:
    st.write("### Dati Città")
    st.dataframe(df_citta)
 with col2:
    st.write("### Dati Boe")
    st.dataframe(df_boe)
    
# Questa è la parte dove "peschi" i dati
# Nota: assicurati che la query SQL nel tuo MeteoDatabase sia corretta
with st.expander("Ultime osservazioni"):    
 try:
    # Esempio di come leggere i dati
    conn = psycopg2.connect(**DB_CONFIG)
    query_citta = "SELECT * FROM m_citta ORDER BY data_rilevamento DESC LIMIT 10;"
    df_citta = pd.read_sql(query_citta, conn)
    query_boe = "SELECT * FROM boe order by data_rilevamento DESC LIMIT 10"
    df_boe = pd.read_sql(query_boe,conn)
    st.write("### Ultimi rilevamenti città")
    st.dataframe(df_citta)
    st.write("### Ultimi rilevamenti boe")
    st.dataframe(df_boe)
    #st.line_chart(df.set_index("data_rilevamento")["temp_aria"])
    conn.close()
 except Exception as e:
    st.error(f"Errore nella connessione al DB: {e}")


    #ora voglio un report per citta e per boe complessivo
 data_attuale = datetime.now();
    # Converti i DataFrame in liste di dizionari prima di passarli alla funzione
lista_citta = df_citta.to_dict(orient='records')
lista_boe = df_boe.to_dict(orient='records')
from types import SimpleNamespace

# Trasforma direttamente la lista di dizionari in una lista di oggetti
lista_citta_oggetti = [SimpleNamespace(**d) for d in df_citta.to_dict(orient='records')]
lista_boe_oggetti = [SimpleNamespace(**d) for d in df_boe.to_dict(orient='records')]

# Ora passali alla funzione
#stampa_report_strutturato(data_attuale, lista_citta_oggetti, lista_boe_oggetti)
# Ora passa queste liste alla tua funzione
st.header("📊 Report Meteorologico Strutturato")
stampa_report_strutturato1(data_attuale, lista_citta_oggetti, lista_boe_oggetti)
 # Crea una linea separatrice pulita

# Inseriamo il report in un contenitore dedicato
# with st.container(border=True):
#     # Qui richiamiamo la funzione che abbiamo sistemato prima
#     # Assicurati di passare le liste pulite come visto negli scorsi passaggi
#     try:
#         stampa_report_strutturato1(data_attuale, lista_citta_oggetti, lista_boe_oggetti)
#     except Exception as e:
#         st.error(f"Errore durante la generazione del report: {e}")