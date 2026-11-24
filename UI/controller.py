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

        try:
            soglia = int(self._view.importo_medio_minimo.value)
            if soglia < 0:
                self._model.costruisci_grafo(soglia)
                self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali:{len(self._model.get_all_nodes())}"))
                self._view.lista_visualizzazione.controls.append(
                    ft.Text(f"Numero di collegamenti:{len(self._model.get_all_edges(soglia))}"))
            else:
                raise ValueError

        except ValueError:
            self._view.alert.show_alert("Formato non valido")
