class Spot:
    def __init__(self, nome_spot, conn):
        self.nome_spot = nome_spot
        self.conn = conn
        self.boa_id = None
        self._trova_boa_piu_vicina()

    def _trova_boa_piu_vicina(self):
        cur = self.conn.cursor()
        # Usiamo solo la tabella spot_meteo
        query = "SELECT id_boa_riferimento FROM spot_meteo WHERE nome_spot = %s;"
        try:
            cur.execute(query, (self.nome_spot,))
            risultato = cur.fetchone()
            if risultato:
                self.boa_id = risultato[0]
            else:
                print(f"Attenzione: Boa non trovata per {self.nome_spot}")
        except Exception as e:
            print(f"Errore DB: {e}")
        finally:
            cur.close()