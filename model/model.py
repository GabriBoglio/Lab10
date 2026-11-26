from database.dao import DAO
import networkx as nx


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._id_map = {}

    def costruisci_grafo(self, threshold):
        self.G.clear()
        self._nodes = DAO.get_all_filiali()
        self._id_map = {f.id: f for f in self._nodes}
        self.G.add_nodes_from(self._nodes)

        self._edges = DAO.get_all_collegamenti()
        for f1_id, f2_id, peso in self._edges:
            if peso >= threshold:
                if f1_id in self._id_map and f2_id in self._id_map:
                    self.G.add_edge(self._id_map[f1_id], self._id_map[f2_id], weight=peso)

    def get_num_edges(self):
        return self.G.number_of_edges()

    def get_num_nodes(self):
        return self.G.number_of_nodes()

    def get_all_edges(self):
        return list(self.G.edges(data=True))