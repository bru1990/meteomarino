import psycopg2

from config import DB_CONFIG

class MeteoDatabase:
    def __init__(self, config):
        self.config = config

    def salva_citta(self, data_rilevamento, c):
        conn = psycopg2.connect(**DB_CONFIG)  #conn = psycopg2.connect(**self.config)
        cursor = conn.cursor()
        query = """
        INSERT INTO m_citta (
            nome, data_rilevamento, temp_aria, vento_intensita, vento_direzione, 
            pioggia, neve, altezza_onda, periodo_onda, direzione_onda, alba, tramonto, lon, lat
        )
        VALUES (%s, %s,%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
    """
        cursor.execute(query, (c.nome, data_rilevamento, c.temp_aria, c.vento_intensita, c.vento_direzione, c.pioggia, c.neve, 
                               c.altezza_onda, c.periodo_onda, c.direzione_onda, c.alba, c.tramonto,float(c.lon), float(c.lat)))
        conn.commit()
        cursor.close()
        conn.close()

    def salva_boa( self,data_rilevamento, b):
        conn = psycopg2.connect(**DB_CONFIG)  #conn = psycopg2.connect(**self.config)
        cursor = conn.cursor()
        query = """
        INSERT INTO boe (data_rilevamento, nome,latitudine,longitudine, altezza_onda, periodo_onda, direzione_onda, temp_acqua)
        VALUES (%s, %s,%s, %s, %s, %s, %s, %s);
        """
        cursor.execute(query, (data_rilevamento, b.nome, b.lat,b.lon, b.altezza_onda, b.periodo_onda, b.direzione_onda, b.temp_acqua))
        conn.commit()
        cursor.close()
        conn.close()

    def popola_spot_automatico(self, nome_spot, nome_citta):
        # Usiamo la connessione già aperta nella classe (self.conn)
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        query = """
        
       INSERT INTO dettagli_spot (
    nome_spot, citta_id, id_boa_riferimento, vento_intensita, 
    vento_direzione, altezza_onda, direzione_onda, periodo_onda
  )
    SELECT 
    %s, ac.id, 
    (SELECT b.id FROM boe b 
     ORDER BY (b.latitudine - ac.lat)^2 + (b.longitudine - ac.lon)^2 ASC LIMIT 1),
    c.vento_intensita, c.vento_direzione, c.altezza_onda, c.direzione_onda, c.periodo_onda
    FROM anagrafica_citta ac
        JOIN m_citta c ON ac.nome = c.nome  -- JOIN SUL NOME, NON SULL'ID!
    WHERE c.nome = %s
    ORDER BY c.data_rilevamento DESC -- Prendi sempre l'ultima misurazione disponibile
    LIMIT 1
        ON CONFLICT (nome_spot) DO NOTHING;
        """
        
        cursor.execute(query, (nome_spot, nome_citta))
        conn.commit()
        cursor.close()
        conn.close()


