from database.DB_connect import DBConnect
from model.banca import Banca
from model.bonifico import Bonifico
from model.filiale import Filiale
from model.connessioni import Connessioni

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_filiali():

        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT * FROM filiale """

        cursor.execute(query)

        for row in cursor:
            result[row['id']] = Filiale(**row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_banche():

        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT * FROM banca """

        cursor.execute(query)
        for row in cursor:
            result.append(Banca(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_bonifici():

        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT * FROM bonifico """
        cursor.execute(query)

        for row in cursor:
            result.append(Bonifico(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_connessioni():

        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)

        query = """ SELECT 
                        LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                        GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                        SUM(importo) AS importo_totale,
                        COUNT(*) AS n_bonifici
                    FROM bonifico
                    GROUP BY f1, f2"""

        cursor.execute(query)

        for row in cursor:
            result.append(Connessioni(**row))

        cursor.close()
        conn.close()
        return result
