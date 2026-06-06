import matplotlib.pyplot as plt
import networkx as nx


def create_graph_plot(graph, shortest_path=None):

    G = nx.Graph()

    for node in graph:

        for neighbor, weight in graph[node]:

            G.add_edge(
                node,
                neighbor,
                weight=weight
            )

    pos = nx.spring_layout(G, seed=42)

    fig, ax = plt.subplots(figsize=(8, 6))

    nx.draw(
        G,
        pos,
        ax=ax,
        with_labels=True,
        node_size=2500,
        font_size=12
    )

    edge_labels = nx.get_edge_attributes(
        G,
        "weight"
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels,
        ax=ax
    )

    if shortest_path:

        path_edges = list(
            zip(
                shortest_path,
                shortest_path[1:]
            )
        )

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=path_edges,
            width=4,
            ax=ax
        )

    ax.set_title(
        "Intelligent Route Planner"
    )

    return fig