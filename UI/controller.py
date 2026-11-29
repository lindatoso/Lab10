import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO

        # svuotare i contenuti della list view
        self._view.lista_visualizzazione.controls.clear()

        # blocco try - except per gestire eccezioni
        try:
            # la soglia è il valore inserito nel textfield --> provo a trasformarlo in intero
            soglia = int(self._view.importo_medio_minimo.value)

            # se la soglia è maggiore di 0
            if soglia > 0:
                # chiamare funzione per costruire il grafo, passando il parametro
                self._model.costruisci_grafo(soglia)

                # aggiungere alla list view il numero di nodi del grafo (lunghezza della lista con tutti i nodi)
                self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali: {len(self._model.get_all_nodes())}"))

                # aggiungere alla list view il numero di archi del grafo (lunghezza della lista di bonifici)
                self._view.lista_visualizzazione.controls.append(
                    ft.Text(f"Numero di collegamenti: {len(self._model.get_all_edges(soglia))}"))

                # indice da 0 alla luunghezza della lista di archi
                for i in range(0, len(self._model.get_all_edges(soglia))):
                    # aggiungere alla list view:
                    # - numero progressivo
                    # - campo nome dell'elemento i-esimo della lista di nodi di partenza
                    # - campo nome dell'elemento i-esimo della lista di nodi di destinazione
                    # - media degli importi
                    self._view.lista_visualizzazione.controls.append(ft.Text(f"{i+1}) [{self._model.nodes_p[i].nome} --> {self._model.nodes_d[i].nome}] -- Importo medio per bonifico: € {int(self._model.get_all_edges(soglia)[i]['media'])}"))

            else:
                # se il valore della soglia è negativo, sollevare errore
                raise ValueError

        except ValueError:
            # per valueerror mostrare finestra di alert
            self._view.alert.show_alert("Formato non valido")
