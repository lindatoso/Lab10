from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = []
        self._edges = []
        self.G = nx.Graph()



    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO

        self.G.clear()
        bonifici = DAO.read_nodi_bonifico(threshold)
        filiali = self.get_all_nodes()

        for filiale in filiali:
            self.G.add_node(filiale)

        for bonifico in bonifici:
            u = bonifico['nodo 1']
            v = bonifico['nodo 2']
            self.G.add_edge(u,v)

        print(self.G)



    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO

        bonifici = DAO.read_nodi_bonifico()
        return len(bonifici)



    def get_all_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO

        filiali = DAO.read_all_filiali()
        return filiali

    def get_all_edges(self, threshold):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO



