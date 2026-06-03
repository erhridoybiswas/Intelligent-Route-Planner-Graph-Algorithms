# 🚀 Intelligent Route Planner Using Graph Algorithms

A complete Data Structures & Algorithms project that finds the shortest route between locations using **Dijkstra's Algorithm**, with a Flask web interface and interactive map visualization.

![Demo Screenshot](images/demo.png)

## 📌 Problem Statement
Finding the optimal route in a road network is a classic computer science problem. This project models a city as a weighted graph and computes the shortest path between any two locations, demonstrating core DSA concepts.

## 🧠 DSA Concepts Used
- **Graph representation** (Adjacency List)
- **Breadth‑First Search (BFS)** – unweighted shortest path
- **Depth‑First Search (DFS)** – connectivity and traversal
- **Dijkstra’s Algorithm** – shortest path in weighted graphs
- **Priority Queue / Min‑Heap** – efficient node selection
- **Path Reconstruction** – backtracking

## ✨ Features
- Load a custom city map from a JSON file (nodes & weighted edges)
- Web interface to select source and destination
- Computes shortest path using Dijkstra
- Displays total distance, number of steps, and exact route
- Interactive map (Folium/Leaflet) showing the path
- Clean, modular codebase (Python + Flask + HTML/CSS)

## 📁 Folder Structure
Intelligent-Route-Planner-Graph-Algorithms/
├── data/ # City map dataset (JSON)
├── src/ # Graph engine (DSA module)
├── static/ # CSS styles
├── templates/ # HTML templates
├── outputs/ # Generated maps (gitignored)
├── images/ # Screenshots
├── app.py # Flask web server
├── requirements.txt # Dependencies
├── .gitignore
└── README.md
## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Intelligent-Route-Planner-Graph-Algorithms.git
   cd Intelligent-Route-Planner-Graph-Algorithms

   Install dependencies:

bash
pip install -r requirements.txt
Run the Flask server:

bash
python app.py
Open your browser and navigate to http://127.0.0.1:5000/

📸 Sample Output
( check image folder)

📚 Learning Outcomes
Implementing graph algorithms from scratch

Building a full‑stack application with Flask

Data modelling using adjacency lists

Visualizing algorithms with interactive maps

Preparing for technical interviews (DSA + system design)

🔖 Tags
python flask graph-algorithms dijkstra data-structures route-planner dsa-project map-visualization

