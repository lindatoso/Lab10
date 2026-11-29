from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        # inizializzare lista vuota di nodi di partenza e nodi di destinazione
        self._nodes_p = []
        self._nodes_d = []

        # creare grafo vuoto
        self.G = nx.Graph()



    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO

        # svuotare i contenuti di grafo e liste nodi
        self.G.clear()
        self._nodes_p.clear()
        self._nodes_d.clear()

        # richiamare funzione nel dao per estrarre le informazioni sui bonifici, passando il parametro
        bonifici = DAO.read_nodi_bonifico(threshold)

        # richiamare funzione per ottenere tutte le filiali (nodi)
        filiali = self.get_all_nodes()

        # per ogni filiale aggiungere un nodo al grafo
        for filiale in filiali:
            self.G.add_node(filiale)

        # per ogni bonifico nella lista di bonifici
        for bonifico in bonifici:
            # assegnare variabili ai nodi (solo id)
            u = bonifico['nodo 1']
            v = bonifico['nodo 2']

            # settare variabili per confronto con nodi presenti nel grafo
            nodo_1 = None
            nodo_2 = None

            # per ogni filiale tra le filiali
            for filiale in filiali:

                # se u corrisponde all'id della filiale in esame
                if u == filiale.id:
                    # aggiungere la filiale tra la lista dei nodi di partenza e assegnare la filiale al primo nodo
                    self._nodes_p.append(filiale)
                    nodo_1 = filiale

                # se v corrisponde all'id della filiale in esame
                if v == filiale.id:
                    # aggiungere la filiale tra la lista dei nodi di arrivo e assegnare la filiale al secondo nodo
                    self._nodes_d.append(filiale)
                    nodo_2 = filiale

                # se entrambi i nodi sono diversi da None
                if nodo_1 and nodo_2:
                    # creare arco tra i nodi con peso uguale alla media degli importi
                    self.G.add_edge(nodo_1, nodo_2, peso=bonifico["media"])

        # print di debug
        print(f"DEBUG GRAFO --> {self.G}")



    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO

        # il numero di archi del grafo è la lunghezza della lista di bonifici
        # ogni bonifico è in realtà l'insieme dei bonifici avvenuti tra due filiali

        bonifici = DAO.read_nodi_bonifico()
        return len(bonifici)



    def get_all_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO

        # richiamare funzione nel dao per leggere tutte le filiali

        filiali = DAO.read_all_filiali()
        return filiali

    def get_all_edges(self, threshold):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO

        # richiamre funzione nel dao per leggere tutti i bonifici, passando il parametro

        bonifici = DAO.read_nodi_bonifico(threshold)
        return bonifici

    # -- PROPERTIES PER ACCEDERE ALLE LISTE DI NODI --
    @property
    def nodes_p(self):
        return self._nodes_p

    @property
    def nodes_d(self):
        return self._nodes_d



