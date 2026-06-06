import streamlit as st

from src.graph import Graph
from src.traversal import bfs, dfs
from src.dijkstra import dijkstra
from src.visualization import create_graph_plot


st.set_page_config(
    page_title="Intelligent Route Planner",
    layout="wide"
)

st.title(
    "🗺️ Intelligent Route Planner Using Graph Algorithms"
)

graph_obj = Graph()
graph = graph_obj.load_from_json(
    "data/city_graph.json"
)

locations = list(graph.keys())

st.sidebar.header(
    "Choose Operation"
)

option = st.sidebar.selectbox(
    "Operation",
    [
        "Display Graph",
        "BFS Traversal",
        "DFS Traversal",
        "Find Shortest Route"
    ]
)

if option == "Display Graph":

    st.subheader(
        "Graph Visualization"
    )

    fig = create_graph_plot(graph)

    st.pyplot(fig)

elif option == "BFS Traversal":

    start = st.selectbox(
        "Select Starting Node",
        locations
    )

    if st.button(
        "Run BFS"
    ):

        result = bfs(
            graph,
            start
        )

        st.success(
            f"BFS Traversal: {' → '.join(result)}"
        )

elif option == "DFS Traversal":

    start = st.selectbox(
        "Select Starting Node",
        locations
    )

    if st.button(
        "Run DFS"
    ):

        result = dfs(
            graph,
            start
        )

        st.success(
            f"DFS Traversal: {' → '.join(result)}"
        )

elif option == "Find Shortest Route":

    source = st.selectbox(
        "Source",
        locations
    )

    destination = st.selectbox(
        "Destination",
        locations
    )

    if st.button(
        "Find Route"
    ):

        path, distance = dijkstra(
            graph,
            source,
            destination
        )

        st.subheader(
            "Route Summary"
        )

        st.write(
            f"**Shortest Path:** {' → '.join(path)}"
        )

        st.write(
            f"**Total Distance:** {distance} km"
        )

        fig = create_graph_plot(
            graph,
            path
        )

        st.pyplot(fig)