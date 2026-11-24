from database.DB_connect import DBConnect
from model.banca import Banca
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_banche():
        cnx = DBConnect.get_connection()
        try:
            cursore = cnx.cursor()
            try:
                query = """select * from banche"""

                cursore.execute(query)

                result = []
                for row in cursore:
                    banca = Banca(*row)
                    result.append(banca)

                return result

            finally:
                cursore.close()
        finally:
            cnx.close()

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

    @staticmethod
    def read_nodi_bonifico(soglia):
        cnx = DBConnect.get_connection()
        try:
            cursore = cnx.cursor()
            try:
                query = """select LEAST(b.id_filiale_origine , b.id_filiale_destinazione) as nodo_1 , 
                                  GREATEST(b.id_filiale_origine , b.id_filiale_destinazione ) as nodo_2, 
                                  sum(b.importo) as importo_totale  from bonifico b 
                            group by LEAST(b.id_filiale_origine , b.id_filiale_destinazione), GREATEST(b.id_filiale_origine , b.id_filiale_destinazione )
                            having sum(b.importo) > %s"""

                cursore.execute(query, (soglia,))

                result = []
                for row in cursore:
                    bonifico = {'nodo 1':row[0],
                                'nodo 2':row[1],
                                'importo totale':row[2]}
                    result.append(bonifico)

                return result

            finally:
                cursore.close()
        finally:
            cnx.close()
