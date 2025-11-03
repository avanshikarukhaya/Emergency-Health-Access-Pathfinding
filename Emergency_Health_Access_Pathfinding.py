import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np
from collections import deque
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

grid = [
    ['S', 0,  0,  1,  0,  0, 'H'],
    [1,   1,  0,  1,  0,  1,  0],
    [0,   0,  0,  0,  'P', 0,  0],
    [0,  'P', 1,  1,  1,  0,  0],
    [0,   0,  0,  0,  0,  0,  0],
]

rows, cols = len(grid), len(grid[0])

for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 'S':
            start = (i, j)
        elif grid[i][j] == 'H':
            end = (i, j)

def bfs(grid, start, end):
    directions = [(-1,0), (1,0), (0,-1), (0,1)] 
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        (x, y), path = queue.popleft()
        if (x, y) == end:
            return path  

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < rows and 0 <= ny < cols and
                grid[nx][ny] != 1 and
                grid[nx][ny] != 'P' and
                (nx, ny) not in visited
            ):
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))
    return None

def visualize(canvas_frame):
    path = bfs(grid, start, end)
    color_map = {
        0: 'white',   
        1: 'black',   
        'P': 'red',   
        'S': 'green', 
        'H': 'blue'   
    }

    colors = [[color_map.get(cell, 'white') for cell in row] for row in grid]
    data = np.zeros((rows, cols, 3))
    for i in range(rows):
        for j in range(cols):
            data[i, j] = mcolors.to_rgb(colors[i][j])

    fig, ax = plt.subplots(figsize=(5, 4))
    ax.imshow(data, interpolation='nearest')

    if path:
        for (x, y) in path:
            plt.scatter(y, x, color='teal', s=120)

    legend_patches = [
        mpatches.Patch(color='white', label='Safe Road'),
        mpatches.Patch(color='black', label='Blocked Road'),
        mpatches.Patch(color='red', label='Polluted Area'),
        mpatches.Patch(color='green', label='Start (S)'),
        mpatches.Patch(color='blue', label='Hospital (H)'),
        mpatches.Patch(color='teal', label='Safe Path'),
    ]
    plt.legend(handles=legend_patches, loc='upper left', bbox_to_anchor=(1, 1))
    plt.title("Emergency Health Access Pathfinding (BFS)", pad=15)
    plt.axis('off')

    canvas = FigureCanvasTkAgg(fig, master=canvas_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    if path:
        messagebox.showinfo("Result", f" Shortest Safe Route Found:\n{path}")
    else:
        messagebox.showwarning("Result", " No Safe Route Found!")

root = tk.Tk()
root.title("Emergency Health Access Pathfinding (BFS)")
root.geometry("800x700")
root.config(bg="#e3f2fd")

title_label = tk.Label(root, text="Emergency Health Access Pathfinding System",
                       font=("Helvetica", 18, "bold"), bg="#e3f2fd", fg="#0d47a1")
title_label.pack(pady=15)

desc_label = tk.Label(root, text="Using BFS Algorithm to find the safest and fastest route to the hospital.",
                      font=("Arial", 12), bg="#e3f2fd", fg="#37474f")
desc_label.pack(pady=5)

canvas_frame = tk.Frame(root, bg="white", bd=2, relief="sunken")
canvas_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

btn = tk.Button(root, text="Find Safe Route", font=("Arial", 14, "bold"),
                bg="#0288d1", fg="white", relief="raised", padx=15, pady=5,
                command=lambda: visualize(canvas_frame))
btn.pack(pady=10)

root.mainloop()
