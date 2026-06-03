from flask import Flask, render_template, request, send_from_directory
import folium
import os
from src.graph_engine import load_graph_from_json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Load graph
GRAPH_PATH = os.path.join('data', 'city_map.json')
graph = load_graph_from_json(GRAPH_PATH)


@app.route('/', methods=['GET', 'POST'])
def index():
    route_info = None
    map_html = None
    error = None
    source = None
    dest = None

    if request.method == 'POST':
        source = request.form.get('source')
        dest = request.form.get('destination')

        if not source or not dest:
            error = "Please select both source and destination."

        elif source == dest:
            error = "Source and destination cannot be the same."

        else:
            try:
                distances, previous = graph.dijkstra(source)

                if distances[dest] == float('inf'):
                    error = f"No route exists between {source} and {dest}."

                else:
                    path = graph.reconstruct_path(previous, dest)

                    route_info = {
                        'path': path,
                        'total_distance': round(distances[dest], 2),
                        'steps': len(path) - 1
                    }

                    map_html = generate_map(path)

            except Exception as e:
                error = str(e)

    return render_template(
        'index.html',
        nodes=sorted(graph.nodes),
        source=source,
        dest=dest,
        route_info=route_info,
        map_html=map_html,
        error=error
    )


def generate_map(path):

    node_coords = {
        "Airport": (40.7128, -74.0059),
        "Central Station": (40.7589, -73.9851),
        "City Mall": (40.7549, -73.9840),
        "University": (40.7295, -73.9965),
        "Hospital": (40.7431, -73.9890),
        "Park": (40.7408, -73.9823),
        "Stadium": (40.7549, -73.9780),
        "Library": (40.7520, -73.9809),
        "Tech Park": (40.7489, -73.9750),
        "Residential Area": (40.7377, -73.9817),
        "Downtown": (40.7421, -73.9713),
        "Museum": (40.7386, -73.9894),
        "Zoo": (40.7678, -73.9705),
        "Industrial Zone": (40.7829, -73.9654),
        "Shopping Complex": (40.7891, -73.9680)
    }

    default_coord = (40.75, -73.98)

    center = node_coords.get(path[0], default_coord)

    m = folium.Map(
        location=center,
        zoom_start=13
    )

    for i, node in enumerate(path):

        coord = node_coords.get(node, default_coord)

        if i == 0:
            icon = folium.Icon(color='green')

        elif i == len(path) - 1:
            icon = folium.Icon(color='red')

        else:
            icon = folium.Icon(color='blue')

        folium.Marker(
            coord,
            popup=node,
            icon=icon
        ).add_to(m)

    path_coords = [
        node_coords.get(node, default_coord)
        for node in path
    ]

    folium.PolyLine(
        path_coords,
        color="blue",
        weight=5
    ).add_to(m)

    os.makedirs("outputs", exist_ok=True)

    map_file = os.path.join("outputs", "route_map.html")

    m.save(map_file)

    return "/outputs/route_map.html"


@app.route('/outputs/<path:filename>')
def output_files(filename):
    return send_from_directory('outputs', filename)


if __name__ == '__main__':
    os.makedirs("outputs", exist_ok=True)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )