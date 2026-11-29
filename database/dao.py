from database.DB_connect import DBConnect
from model.banca import Banca
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    # -- FUNZIONE PER LEGGERE LE INFORMAZIONI DI TUTTE LE BANCHE --
    @staticmethod
    def read_all_banche():
        # richiamare funzione in DBConnect per creare connessione
        cnx = DBConnect.get_connection()

        # blocco try - finally
        try:
            # creare cursore (in questo caso non dizionario)
            cursore = cnx.cursor()

            # blocco try - finally
            try:
                # scrivere ed eseguire query
                query = """select * from banche"""
                cursore.execute(query)

                # lista vuota
                result = []

                # per ogni riga nel cursore
                for row in cursore:
                    # creare oggetto Banca (da banca.py) e aggiungerlo al risultato
                    banca = Banca(*row)
                    result.append(banca)

                # restituire il risultato
                return result

            finally:
                # chiudere cursore
                cursore.close()
        finally:
            # chiudere connessione
            cnx.close()

    # -- FUNZIONE PER LEGGERE LE INFORMAZIONI DI TUTTE LE FILIALI --
    @staticmethod
    def read_all_filiali():
        cnx = DBConnect.get_connection()
        try:
            cursore = cnx.cursor()
            try:
                query = """select * from filiale"""

                cursore.execute(query)

                result = []
                for row in cursore:
                    filiale = Filiale(*row)
                    result.append(filiale)

                return result

            finally:
                cursore.close()
        finally:
            cnx.close()

    # -- FUNZIONE PER LEGGERE LE INFORMAZIONI DI TUTTI I BONIFICI --
    @staticmethod
    def read_nodi_bonifico(soglia):

        cnx = DBConnect.get_connection()

        try:
            cursore = cnx.cursor()

            try:
                # RISOLUZIONE TRAMITE QUERY SQL
                # raggruppare i bonifici per minore tra gli id di partenza e di arrivo e per maggiore tra gli id di partenza e di arrivo
                #   ossia per ogni coppia con stessi id in ordine diverso, fare in modo che vengano ordinati per raggrupparli insieme (in modo da considerare entrambe le direzioni)
                # imporre condizione: media degli importi maggiore di parametro
                # ordinare in modo ascendente per id di partenza
                # selezionare il minore tra gli id di partenza e di arrivo come nodo 1
                # selezionare il maggiore tra gli id di partenza e di arrivo come nodo 2
                # selezionare la media tra gli importi

                query = """select LEAST(b.id_filiale_origine , b.id_filiale_destinazione) as nodo_1 , 
                                  GREATEST(b.id_filiale_origine , b.id_filiale_destinazione ) as nodo_2, 
                                  AVG(b.importo) as media 
                           from bonifico b 
                           group by LEAST(b.id_filiale_origine , b.id_filiale_destinazione), GREATEST(b.id_filiale_origine , b.id_filiale_destinazione )
                           having AVG(b.importo) > %s
                           order by LEAST(b.id_filiale_origine , b.id_filiale_destinazione)"""

                # eseguire query passando il parametro soglia
                cursore.execute(query, (soglia,))

                result = []

                # per ogni riga nel cursore creare un dizionario bonifico
                for row in cursore:
                    bonifico = {'nodo 1':row[0],
                                'nodo 2':row[1],
                                "media": row[2]}
                    # aggiungere bonifico a risultato
                    result.append(bonifico)

                # lista di dizionari
                return result

            finally:
                cursore.close()
        finally:
            cnx.close()
