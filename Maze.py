
import tkinter as tk
from collections import deque

maze = [
    "S...#....",
    ".#..#....",
    ".#.......",
    "...##...E"
]

start = (0, 0)
end = (3, 8)

CELL = 50

root = tk.Tk()
root.title("Maze Solver")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=450,
    height=200,
    bg="white"
)
canvas.pack(padx=10, pady=10)
def neighbors(r, c):
    directions = [
        (0, 1), (1, 0),
        (0, -1), (-1, 0)
    ]

    result = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc

        if (0 <= nr < len(maze)
                and 0 <= nc < len(maze[0])
                and maze[nr][nc] != "#"):
            result.append((nr, nc))

    return result
def bfs():
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        current, path = queue.popleft()

        if current == end:
            return path

        for nxt in neighbors(*current):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))

    return []
def dfs():
    stack = [(start, [start])]
    visited = {start}

    while stack:
        current, path = stack.pop()

        if current == end:
            return path

        for nxt in neighbors(*current):
            if nxt not in visited:
                visited.add(nxt)
                stack.append((nxt, path + [nxt]))

    return []
def draw(path=[]):
    canvas.delete("all")

    for r, row in enumerate(maze):
        for c, value in enumerate(row):

            x1 = c * CELL
            y1 = r * CELL
            x2 = x1 + CELL
            y2 = y1 + CELL

            color = "white"

            if value == "#":
                color = "black"
            elif value == "S":
                color = "green"
            elif value == "E":
                color = "red"
            elif (r, c) in path:
                color = "yellow"

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="gray"
            )

            if value in ("S", "E"):
                canvas.create_text(
                    (x1+x2)/2,
                    (y1+y2)/2,
                    text=value,
                    fill="white",
                    font=("Arial", 16, "bold")
                )
def run_bfs():
    path = bfs()
    draw(path)
    result.config(
        text=f"BFS Path Length: {len(path)-1 if path else 0}"
    )
def run_dfs():
    path = dfs()
    draw(path)
    result.config(
        text=f"DFS Path Length: {len(path)-1 if path else 0}"
    )
def reset():
    draw()
    result.config(text="Choose an algorithm")
buttons = tk.Frame(root)
buttons.pack(pady=5)
tk.Button(
    buttons, text="Run BFS",
    width=12, command=run_bfs
).grid(row=0, column=0, padx=5)
tk.Button(
    buttons, text="Run DFS",
    width=12, command=run_dfs
).grid(row=0, column=1, padx=5)
tk.Button(
    buttons, text="Reset",
    width=12, command=reset
).grid(row=0, column=2, padx=5)
result = tk.Label(
    root,
    text="Choose an algorithm",
    font=("Arial", 12)
)
result.pack(pady=10)
draw()
root.mainloop()