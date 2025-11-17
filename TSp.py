import tkinter as tk
from tkinter import simpledialog, messagebox
import math

# ---------- Prim's Algorithm ----------
def prim_mst(graph, start):
    n = len(graph)
    selected = [False] * n
    parent = [-1] * n
    key = [float('inf')] * n
    key[start] = 0

    for _ in range(n):
        u = min((i for i in range(n) if not selected[i]), key=lambda i: key[i], default=None)
        if u is None:
            break
        selected[u] = True

        for v in range(n):
            if graph[u][v] > 0 and not selected[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u

    return parent


# ---------- Draw Graph ----------
def draw_graph(cities, graph, parent, start_city, end_city, canvas):
    canvas.delete("all")
    n = len(cities)
    cx, cy = 250, 200
    r = 150
    pos = {}

    # Arrange cities circularly
    for i in range(n):
        angle = 2 * math.pi * i / n
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        pos[cities[i]] = (x, y)

    # Draw all edges (light gray)
    for i in range(n):
        for j in range(i + 1, n):
            if graph[i][j] != 0 and graph[i][j] != 9999:
                x1, y1 = pos[cities[i]]
                x2, y2 = pos[cities[j]]
                canvas.create_line(x1, y1, x2, y2, fill="lightgray", width=1)
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                canvas.create_text(mx, my, text=str(graph[i][j]), font=("Arial", 8), fill="gray")

    # Draw MST edges (blue)
    for i in range(n):
        if parent[i] != -1:
            x1, y1 = pos[cities[i]]
            x2, y2 = pos[cities[parent[i]]]
            canvas.create_line(x1, y1, x2, y2, fill="blue", width=3)

    # Draw nodes
    for i, city in enumerate(cities):
        x, y = pos[city]
        if city == start_city:
            color = "lightgreen"
        elif city == end_city:
            color = "lightcoral"
        else:
            color = "#d9ecff"
        canvas.create_oval(x - 20, y - 20, x + 20, y + 20, fill=color, outline="black", width=2)
        canvas.create_text(x, y, text=city, font=("Arial", 9, "bold"))

    canvas.create_text(cx, 20, text="Minimum Spanning Tree (Prim’s Algorithm)", font=("Arial", 13, "bold"), fill="darkblue")


# ---------- Main Function ----------
def find_mst():
    try:
        n = int(city_count_entry.get())
        if n < 2:
            messagebox.showerror("Error", "Please enter at least 2 cities.")
            return

        # Take all city names
        cities = []
        for i in range(n):
            city_name = simpledialog.askstring("City Name", f"Enter name of city {i + 1}:")
            if not city_name:
                messagebox.showerror("Error", "City name cannot be empty.")
                return
            cities.append(city_name)

        # Ask start city first
        start_city = simpledialog.askstring("Start City", "Enter Start City Name:")
        if start_city not in cities:
            messagebox.showerror("Error", "Start city must be from the entered list.")
            return

        # Take distances between cities
        graph = [[0] * n for _ in range(n)]
        messagebox.showinfo("Distances", "Enter distances between cities (0 or cancel to skip connection).")

        for i in range(n):
            for j in range(i + 1, n):
                dist = simpledialog.askinteger("Distance", f"Enter distance between {cities[i]} and {cities[j]} (or 0 to skip):")
                if dist is None:
                    dist = 0
                graph[i][j] = graph[j][i] = dist

        # Ask end city after all distances
        end_city = simpledialog.askstring("End City", "Enter End City Name:")
        if end_city not in cities:
            messagebox.showerror("Error", "End city must be from the entered list.")
            return

        start_idx = cities.index(start_city)
        parent = prim_mst(graph, start_idx)

        total_distance = 0
        for i in range(n):
            if parent[i] != -1:
                total_distance += graph[i][parent[i]]

        mst_edges = []
        for i in range(n):
            if parent[i] != -1:
                mst_edges.append(f"{cities[parent[i]]} — {cities[i]} ({graph[i][parent[i]]} km)")

        result_text = f"Start City: {start_city}\nEnd City: {end_city}\n\n"
        result_text += "Minimum Spanning Tree Edges:\n"
        result_text += "\n".join(mst_edges)
        result_text += f"\n\nTotal Minimum Distance: {total_distance} km"

        output_label.config(text=result_text)
        draw_graph(cities, graph, parent, start_city, end_city, canvas)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number of cities.")


# ---------- GUI Setup ----------
window = tk.Tk()
window.title("Tourist Route Optimizer (Prim’s Algorithm)")
window.geometry("640x700")
window.configure(bg="#e6f2ff")

tk.Label(window, text="Enter number of cities:", bg="#e6f2ff", font=("Arial", 12, "bold")).pack(pady=10)
city_count_entry = tk.Entry(window, width=10, font=("Arial", 12))
city_count_entry.pack(pady=5)

tk.Button(window, text="Find Optimal Connections", command=find_mst, bg="#007acc", fg="white",
          font=("Arial", 12, "bold"), width=28).pack(pady=10)

output_label = tk.Label(window, text="", bg="#e6f2ff", font=("Arial", 11), justify="left", wraplength=550)
output_label.pack(pady=10)

canvas = tk.Canvas(window, width=560, height=420, bg="white", relief="solid", bd=1)
canvas.pack(pady=10)

window.mainloop()