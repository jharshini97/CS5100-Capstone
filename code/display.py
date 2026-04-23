"""
Jharshini Vejaya Kumar
CS5100 Capstone
Display grid
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

COLORS = {"wall": (0.20, 0.20, 0.22), "normal": (0.97, 0.97, 0.96),
          "expanded": (0.70, 0.85, 0.95), "path": (0.94, 0.62, 0.15),
          "start": (0.11, 0.62, 0.15), "goal": (0.85, 0.35, 0.19)}


def display_grid(grid, start, goal, grid_type, path = None, expanded = None):
    """
    Function to display grid
    takes in the grid (np array), start cell (tuple), goal cell (tuple), grid type (string)
    and optionally to display A* reults the path (list), expanded nodes/cells (tuple)
    The displays are saved as images in a folder called results in the same directory
    """
    rows, cols = grid.shape
    rgb = np.zeros((rows, cols, 3))

    # Color walls and normal cells
    for row in range(rows):
        for col in range(cols):
            if grid[row, col] == 1:
                rgb[row, col] = COLORS["wall"]
            else:
                rgb[row, col] = COLORS["normal"]

    # Color expanded nodes
    if expanded is not None and len(expanded) > 0:
        for (row, col) in expanded:
            if (row, col) != start and (row, col) != goal:
                rgb[row, col] = COLORS["expanded"]

    # Color path
    if path is not None and len(path) > 0:
        for (row, col) in path:
            if (row, col) != start and (row, col) != goal:
                rgb[row, col] = COLORS["path"]

    # Color start and goal last so they stay visible
    rgb[start[0], start[1]] = COLORS["start"]
    rgb[goal[0], goal[1]] = COLORS["goal"]

    fig, ax = plt.subplots(figsize = (6, 6))
    ax.imshow(rgb, interpolation = "nearest")

    # Draw grid lines
    for x in range(cols + 1):
        ax.axvline(x - 0.5, color = "grey", linewidth = 0.3, alpha = 0.4)
    for y in range(rows + 1):
        ax.axhline(y - 0.5, color = "grey", linewidth = 0.3, alpha = 0.4)

    # Labels for start and goal
    label_fontsize = max(4, 10 - rows // 10)
    ax.text(start[1], start[0], "S", ha = "center", va = "center",
            fontsize = label_fontsize, fontweight = "bold", color = "white")
    ax.text(goal[1], goal[0], "G", ha = "center", va = "center",
            fontsize = label_fontsize, fontweight = "bold", color = "white")

    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(grid_type, fontsize = 13, pad = 10)

    legend_patches = [mpatches.Patch(color = COLORS["start"], label = "Start"),
        mpatches.Patch(color = COLORS["goal"], label = "Goal")]

    if expanded is not None and len(expanded) > 0:
        legend_patches.append(mpatches.Patch(color = COLORS["expanded"],
                                             label=f"Expanded ({len(expanded)} nodes)"))

    if path is not None and len(path) > 0:
        legend_patches.append(mpatches.Patch(color=COLORS["path"],
                                             label=f"Path (length {len(path)})"))

    legend_patches.append(mpatches.Patch(color=COLORS["wall"], label="Wall"))

    ax.legend(handles = legend_patches, loc = "upper right", bbox_to_anchor = (1.38, 1.0),
              fontsize = 9, framealpha = 0.9)

    plt.tight_layout()

    # create results folder if it doesn't exist
    os.makedirs("results", exist_ok = True)

    # sanitize file name: remove spaces. _
    file_title = grid_type.replace(" ", "_").replace(":", "")
    file_name = f"results/{file_title}.png"

    # save image
    plt.savefig(file_name, bbox_inches = "tight")
    
    plt.close()
    
