import tkinter as tk
from tkinter import ttk
import heapq
graph = {
    "Helwan": {"Maadi": 4},
    "Maadi": {"Helwan": 4, "Sadat": 5},
    "Sadat": {"Maadi": 5, "Attaba": 3, "Dokki": 4},
    "Attaba": {"Sadat": 3, "Shubra": 6},
    "Shubra": {"Attaba": 6},
    "Dokki": {"Sadat": 4, "Giza": 5},
    "Giza": {"Dokki": 5}
}

def dijkstra(start, end):
    distances = {station: float("inf") for station in graph}
    previous = {}
    distances[start] = 0
    queue = [(0, start)]

    while queue:
        cost, station = heapq.heappop(queue)

        if station == end:
            break

        if cost > distances[station]:
            continue

        for neighbour, time in graph[station].items():
            new_cost = cost + time
            if new_cost < distances[neighbour]:
                distances[neighbour] = new_cost
                previous[neighbour] = station
                heapq.heappush(queue, (new_cost, neighbour))

    if distances[end] == float("inf"):
        return None, 0

    path = []
    current = end
    while current != start:
        path.append(current)
        current = previous[current]
    path.append(start)
    path.reverse()

    return path, distances[end]


def find_route():
    start = start_box.get()
    end = end_box.get()

    if start == end:
        result.config(text="Choose two different stations.")
        return

    path, time = dijkstra(start, end)

    if path:
        result.config(
            text="Route: " + " -> ".join(path) +
                 "\nTotal time: " + str(time) + " minutes"
        )
    else:
        result.config(text="No route found.")

window = tk.Tk()
window.title("Cairo Metro Route Finder")
window.geometry("450x350")
window.configure(bg="white")

tk.Label(
    window, text="Cairo Metro Route Finder",
    font=("Arial", 18, "bold"), bg="white"
).pack(pady=20)

tk.Label(window, text="Start Station", bg="white").pack()
start_box = ttk.Combobox(
    window, values=list(graph.keys()), state="readonly"
)
start_box.pack(pady=5)
start_box.set("Helwan")

tk.Label(window, text="Destination", bg="white").pack()
end_box = ttk.Combobox(
    window, values=list(graph.keys()), state="readonly"
)
end_box.pack(pady=5)
end_box.set("Giza")

tk.Button(
    window, text="Find Shortest Route",
    command=find_route, bg="#168c91", fg="white",
    font=("Arial", 11, "bold")
).pack(pady=15)

result = tk.Label(
    window, text="", bg="white",
    font=("Arial", 11), wraplength=400
)
result.pack(pady=10)

window.mainloop()
