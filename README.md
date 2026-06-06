# Intelligent Route Planner Using Graph Algorithms

An industry-oriented Data Structures and Algorithms project that simulates route optimization using graph algorithms. This application models locations as graph nodes and roads as weighted edges to find the most efficient path between destinations.

Built using **Python**, **Streamlit**, **NetworkX**, and **Matplotlib**, this project demonstrates real-world applications of graph-based problem solving used in navigation systems and logistics platforms.

---

## Problem Statement

Finding the shortest and most efficient route between locations is a fundamental problem in transportation, logistics, and navigation systems.

This project aims to:

* Represent a city map using graph data structures
* Implement graph traversal techniques
* Find the shortest route using Dijkstra's Algorithm
* Visualize routes through an interactive Streamlit interface

---

## Features

* Interactive Streamlit web interface
* Graph representation using adjacency lists
* Breadth-First Search (BFS) traversal
* Depth-First Search (DFS) traversal
* Dijkstra's Shortest Path Algorithm
* Route reconstruction and total distance calculation
* Graph visualization using NetworkX and Matplotlib
* Highlighting of optimized routes

---

## Technologies Used

* Python
* Streamlit
* NetworkX
* Matplotlib
* Heapq (Priority Queue)

---

## Data Structures and Algorithms Used

### Graphs

Locations are represented as nodes and roads as weighted edges.

### Adjacency List

Efficient graph representation to store connected locations.

### Breadth-First Search (BFS)

Used for graph traversal and exploration.

### Depth-First Search (DFS)

Used to demonstrate alternative graph traversal methods.

### Dijkstra's Algorithm

Computes the shortest path between two locations using a priority queue.

### Min Heap (Priority Queue)

Optimizes node selection during shortest path computation.

---

## Applications

* Navigation Systems (Google Maps)
* Ride Sharing Platforms (Uber, Ola)
* Food Delivery Services (Swiggy, Zomato)
* Logistics and Supply Chain Optimization
* Transportation Planning Systems

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd Intelligent-Route-Planner-Using-Graph-Algorithms
```

### Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

```bash
streamlit run app.py
```

If Streamlit is not recognized:

```bash
python -m streamlit run app.py
```

The application will open automatically in your browser at:

```text
http://localhost:8501
```

---

## Sample Output

### Input

```text
Source: A
Destination: F
```

### Output

```text
Shortest Path:
A → C → B → D → E → F

Total Distance:
13 km
```

---

## Screenshots

### Graph Visualization

![Graph Visualization](images/graph_visualization.png)

### BFS Traversal Output

![BFS Traversal](images/bfs_traversal_output.png)

### DFS Traversal Output

![DFS Traversal](images/dfs_traversal_output.png)

### Shortest Route Output

![Shortest Route](images/shortest_route_output.png)

### Route Visualization

![Route Visualization](images/shortest_route_visualization.png)

---

## Learning Outcomes

Through this project, I gained practical experience in:

* Graph-based problem solving
* Implementing shortest path algorithms
* Applying DSA concepts to real-world scenarios
* Developing interactive applications using Streamlit
* Visualizing graph structures and optimized routes
* Building portfolio-ready software projects

---

## Future Enhancements

* Integration of real-time traffic data
* Implementation of A* Search Algorithm
* Multi-destination route optimization
* Interactive map support
* GPS coordinate-based routing

---

## Author

**Manan Bhanushali**

If you found this project useful, consider giving it a ⭐ on GitHub.
