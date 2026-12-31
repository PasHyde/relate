
#the paths to the text files
Text1 = open(r"C:\path\to\the\file.txt", encoding="utf-8").read()
Text2 = open(r"C:\path\to\the\file.txt", encoding="utf-8").read()
.
.
.

#arrange texts into a tuple
texts = (Text1, Text2,...)

#specify here the names of the texts you wish to use in the network
names = ('Text1', 'Text2',...)

import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import fastnntpy as fn

class Relate:
    def __init__(self, fn, length=2):
        self.fn = fn
        self.length = length
    def shingle(self, string):
        words = string.split()
        return [' '.join(words[i:i + self.length]) for i in range(len(words) - (self.length - 1))]
    def sorensen_dice(self, string_a, string_b):
        shingle1 = self.shingle(string_a)
        shingle2 = self.shingle(string_b)
        intersection = len(set(shingle1) & set(shingle2))
        total = len(set(shingle1)) + len(set(shingle2))
        return (2 * intersection / total) * 100 if total > 0 else 0
    def distance_matrix(self, texts, names=None):
        DM = [[100 - self.sorensen_dice(a, b) for a in texts] for b in texts]
        if names is None:
            names = [f"text_{i+1}" for i in range(len(texts))]
        return pd.DataFrame(DM, columns=names, index=names)
    def neighbornet(self, texts, names):
        self.fn.set_fastnnt_threads(4)
        data = self.distance_matrix(texts, names)
        network = self.fn.run_neighbour_net(data, ordering_method="closest-pair", inference_method="active-set")
        return network
    def draw_network(self, n):
        G = nx.Graph()
        G.add_nodes_from(range(0, len(n.get_node_positions())))
        edges = n.get_graph_edges()
        [G.add_edge(src, tgt, weight=weight) for _, src, tgt, _, weight in edges]
        pos = {i: (x, y) for i, x, y in n.get_node_positions()}
        big_nodes = set(range(1, len(n.get_labels()) + 1))
        mapping_list = n.get_node_translations()
        mapping_dict = dict(mapping_list)
        node_sizes = [10 if node in big_nodes else 0.75 for node in G.nodes()]
        labels = {node: mapping_dict.get(node, str(node)) for node in big_nodes if node in mapping_dict}
        plt.figure(figsize=(20, 20))
        nx.draw(G, pos, labels=labels, node_size=node_sizes, width=0.5, node_color="royalblue", edge_color='royalblue', font_size=10, verticalalignment='bottom')
        plt.title("Relate")
        plt.show()
        return G

if __name__ == "__main__":
    sim = Relate(fn, length=2)
    network = sim.neighbornet(texts, names)
    result = sim.draw_network(network)



