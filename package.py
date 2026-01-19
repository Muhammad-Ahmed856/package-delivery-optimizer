import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import networkx as nx
import matplotlib.pyplot as plt

# ----------------------------
# Initial Graph Data
# ----------------------------
initial_data = {
    "CityA": {"CityB": 10, "CityC": 15},
    "CityB": {"CityA": 10, "CityD": 12, "CityE": 15},
    "CityC": {"CityA": 15, "CityE": 10},
    "CityD": {"CityB": 12, "CityF": 1},
    "CityE": {"CityB": 15, "CityC": 10, "CityF": 5},
    "CityF": {"CityD": 1, "CityE": 5, "CityG": 7},
    "CityG": {"CityF": 7, "CityH": 6},
    "CityH": {"CityG": 6, "CityI": 9},
    "CityI": {"CityH": 9, "CityJ": 4},
    "CityJ": {"CityI": 4}
}

G = nx.Graph()
for u, nbrs in initial_data.items():
    for v, w in nbrs.items():
        G.add_edge(u, v, weight=w)

# ----------------------------
# Graph Functions
# ----------------------------
def add_city(city):
    city = city.strip()
    if not city:
        return False, "City name is empty."
    if city in G:
        return False, f"City '{city}' already exists."

    G.add_node(city)
    return True, f"City '{city}' added."

def add_route(city1, city2, w):
    if not city1 or not city2:
        return False, "Select both cities."
    if city1 == city2:
        return False, "Cannot connect the same city."

    try:
        w = float(w)
    except:
        return False, "Invalid distance."

    G.add_edge(city1, city2, weight=w)
    return True, f"Route added: {city1} ↔ {city2} ({w})"
def remove_city(city):
    if city not in G:
        return False, "City not found."
    G.remove_node(city)
    return True, f"City '{city}' removed."

def shortest_path(src, dst):
    if src not in G or dst not in G:
        return None, None, "Invalid city selected."

    try:
        path = nx.shortest_path(G, src, dst, weight="weight")
        dist = nx.shortest_path_length(G, src, dst, weight="weight")
        return path, dist, None
    except nx.NetworkXNoPath:
        return None, None, "No path exists."

def compute_mst():
    if len(G.nodes()) == 0:
        return None, 0
    T = nx.minimum_spanning_tree(G)
    cost = sum(d["weight"] for _, _, d in T.edges(data=True))
    return T, cost

def connected_components_text():
    comps = list(nx.connected_components(G))
    return "\n".join([f"Component {i}: {', '.join(sorted(c))}" for i, c in enumerate(comps, 1)])

def suggest_delivery_centers(k=3):
    closeness = nx.closeness_centrality(G, distance="weight")
    return sorted(closeness.items(), key=lambda x: -x[1])[:k]

def draw_graph(graph=None, title="Graph"):
    H = graph if graph else G
    plt.figure(figsize=(10, 7))
    pos = nx.spring_layout(H, seed=42)
    nx.draw(H, pos, with_labels=True, node_color="lightblue", node_size=1400)
    nx.draw_networkx_edge_labels(H, pos, edge_labels=nx.get_edge_attributes(H, "weight"))
    plt.title(title)
    plt.show()

# ----------------------------
# GUI Setup
# ----------------------------
root = tk.Tk()
root.title("Package Delivery Routing System")
root.geometry("1000x720")

style = ttk.Style()
style.theme_use("clam")

ttk.Label(root, text="Package Delivery Routing System", font=("Segoe UI", 16, "bold")).pack(pady=10)

main_pane = ttk.Panedwindow(root, orient=tk.HORIZONTAL)
main_pane.pack(fill="both", expand=True, padx=10, pady=10)

left = ttk.Frame(main_pane, width=350)
right = ttk.Frame(main_pane)
main_pane.add(left, weight=1)
main_pane.add(right, weight=3)

# ----------------------------
# Add City
# ----------------------------
city_var = tk.StringVar()

frame = ttk.Labelframe(left, text="Add City")
frame.pack(fill="x", pady=5)

ttk.Entry(frame, textvariable=city_var).pack(side="left", padx=5)
ttk.Button(frame, text="Add", command=lambda: on_add_city()).pack(side="left")

def on_add_city():
    ok, msg = add_city(city_var.get())
    messagebox.showinfo("Info", msg)
    city_var.set("")
    refresh_dropdowns()

# ----------------------------
# Add Route
# ----------------------------
route_a = tk.StringVar()
route_b = tk.StringVar()
route_w = tk.StringVar()

frame = ttk.Labelframe(left, text="Add Route")
frame.pack(fill="x", pady=5)

city1_cb = ttk.Combobox(frame, textvariable=route_a, values=list(G.nodes()))
city2_cb = ttk.Combobox(frame, textvariable=route_b, values=list(G.nodes()))

city1_cb.pack(fill="x", pady=2)
city2_cb.pack(fill="x", pady=2)
ttk.Entry(frame, textvariable=route_w).pack(fill="x", pady=2)
ttk.Button(frame, text="Add Route", command=lambda: on_add_route()).pack(pady=3)

def on_add_route():
    ok, msg = add_route(route_a.get(), route_b.get(), route_w.get())
    messagebox.showinfo("Info", msg)
    refresh_dropdowns()
    route_w.set("")

# ----------------------------
# Remove City
# ----------------------------
remove_var = tk.StringVar()

frame = ttk.Labelframe(left, text="Remove City")
frame.pack(fill="x", pady=5)

remove_cb = ttk.Combobox(frame, textvariable=remove_var, values=list(G.nodes()))
remove_cb.pack(fill="x", pady=2)

ttk.Button(frame, text="Remove", command=lambda: on_remove_city()).pack(pady=3)

def on_remove_city():
    ok, msg = remove_city(remove_var.get())
    messagebox.showinfo("Info", msg)
    refresh_dropdowns()

# ----------------------------
# Shortest Path
# ----------------------------
src_var = tk.StringVar()
dst_var = tk.StringVar()

frame = ttk.Labelframe(left, text="Shortest Path")
frame.pack(fill="x", pady=5)

src_cb = ttk.Combobox(frame, textvariable=src_var, values=list(G.nodes()))
dst_cb = ttk.Combobox(frame, textvariable=dst_var, values=list(G.nodes()))

src_cb.pack(fill="x", pady=2)
dst_cb.pack(fill="x", pady=2)

ttk.Button(frame, text="Compute", command=lambda: on_compute_path()).pack(pady=3)

def on_compute_path():
    path, dist, err = shortest_path(src_var.get(), dst_var.get())
    result_box.delete("1.0", tk.END)
    if err:
        result_box.insert(tk.END, err)
    else:
        result_box.insert(tk.END, f"Path: {' → '.join(path)}\nDistance: {dist}\n")

# ----------------------------
# Network Analysis
# ----------------------------
frame = ttk.Labelframe(left, text="Network Analysis")
frame.pack(fill="x", pady=5)

ttk.Button(frame, text="Show MST", command=lambda: on_mst()).pack(fill="x", pady=2)
ttk.Button(frame, text="Connected Components", command=lambda: on_components()).pack(fill="x", pady=2)
ttk.Button(frame, text="Suggest Centers", command=lambda: on_centers()).pack(fill="x", pady=2)

def on_mst():
    T, cost = compute_mst()
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, f"MST Cost: {cost}\n")
    for a, b, d in T.edges(data=True):
        result_box.insert(tk.END, f"{a} ↔ {b}: {d['weight']}\n")
    draw_graph(T, title="Minimum Spanning Tree")

def on_components():
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, connected_components_text())

def on_centers():
    centers = suggest_delivery_centers(4)
    result_box.delete("1.0", tk.END)
    for c, score in centers:
        result_box.insert(tk.END, f"{c} - {round(score, 4)}\n")

# ----------------------------
# Quick Action Buttons (RESTORED)
# ----------------------------
quick_frame = ttk.Frame(right)
quick_frame.pack(fill="x", pady=5)

ttk.Button(quick_frame, text="Clear Output",
           command=lambda: result_box.delete("1.0", tk.END)).pack(side="left", padx=5)

ttk.Button(quick_frame, text="Show Graph",
           command=lambda: draw_graph()).pack(side="left", padx=5)

# ----------------------------
# Output Box
# ----------------------------
frame = ttk.Labelframe(right, text="Output")
frame.pack(fill="both", expand=True)

result_box = scrolledtext.ScrolledText(frame, wrap=tk.WORD)
result_box.pack(fill="both", expand=True)

# ----------------------------
# Dropdown Refresh
# ----------------------------
def refresh_dropdowns():
    nodes = list(G.nodes())
    city1_cb["values"] = nodes
    city2_cb["values"] = nodes
    remove_cb["values"] = nodes
    src_cb["values"] = nodes
    dst_cb["values"] = nodes

# ----------------------------
# Start App
# ----------------------------
root.mainloop()

