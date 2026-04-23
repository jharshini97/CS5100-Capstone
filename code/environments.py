"""
CS 5100 Capstone
Effect of Heuristics in A* Search
Grid Environments
"""

import numpy as np
import random

# set up grid
def create_open_grid(size = 21):
    """
    Function to create an open grid of the specified size. Minimum allowable size is 5.
    Function takes in size (integer) which specifies the width and height of the gird
    Starting position = top left corner of grid
    Goal = bottom right corner of grid
    Grid is a np array that has value = 0 for unblocked cells i.e. all cells within
    the grid and 1 for walls (borders only)
    Function returns the grid, starting coordinates and goal coordinates
    """
    if size < 5:
        raise ValueError("Grid size must be at least 5")

    grid  = np.zeros((size, size), dtype=int)

    # set borders = 1 (walls)
    grid[0,:] = 1 # top row
    grid[-1, :] = 1 # bottom row
    grid[:, 0] = 1 # left column
    grid[:, -1] = 1 # right column

    start = (1, 1) # starting position
    goal = (size - 2, size - 2) # goal position

    return grid, start, goal

def maze_paths(grid, size, cell):
    """
    Function to generate maze paths using recursive backtracking
    Takes in the grid (np array), size of grid (integer), and cell (tuple)
    """
    row, col = cell
    
    # list of moves, can move 2 steps up/down/left/right (wall cell
    #between cell and neighbor cells )
    moves = [(row - 2, col), (row + 2, col), (row, col - 2), (row,col + 2)]
    random.shuffle(moves) # randomize moves to allow generation of different mazes

    for move_row, move_col in moves:
        # if neighbor cell is within grid bounds and neighbor cell is a wall
        if (1 <= move_row < size - 1 and 1 <= move_col < size - 1) and grid[move_row, move_col] == 1:
            # unblock neighbor cell
            grid[move_row, move_col] = 0
            # unblock cell between cell and neighbor cell
            grid[(row + move_row) // 2, (col + move_col) // 2] = 0
            maze_paths(grid, size, (move_row, move_col))

    
def create_maze_grid(size, seed = None):
    """
    Function to generate maze grid using recursive backtracking
    Takes in size (integer) and optionally random seed (integer, default = None)
    Minimum size = 5, odd numbers required for recursive backtracking. IF even number entered
    number will be rounded up to the nearest odd number
    Random seed is used if maze needs to be reproduced

    grid is a numpy array
    unblocked cells in grid has value zero, blocked cells/walls have value 1
    starting position is top left corner
    goal position is bottom right corner

    function returns gird, starting position, and goal position
    """
    if seed is not None:
        random.seed(seed)

    if size < 5:
        raise ValueError("Maze size must be at least 5")

    # round size up to nearest odd number if it is even
    if size % 2 == 0:
        size += 1

    grid = np.ones((size, size), dtype = int) # set all grid cell values = 1

    start = (1, 1)
    goal = (size - 2, size - 2)
    grid[start] = 0 # unblock start cell

    maze_paths(grid, size, start) # generate maze pathways using recursive backtracking
    grid[goal] = 0 # ensure goal cell is unblocked

    return grid, start, goal

def check_path(grid, start, goal):
    """
    Function to check that a path exists between start and goal cells in the random obstacle grid
    using BFS
    returns true if path exists, false otherwise
    """
    rows, cols = grid.shape
    visited = set() # set to track visited cells
    queue = [start] # queue to store unvisited neighbor cells
    visited.add(start)

    # while queue is not empty
    while queue:
        # remove the first cell in the queue
        cell = queue.pop(0)

        # if the cell is goal cell, path exists, return True
        if cell == goal:
            return True

        row, col = cell
        # create list of neighbor cells
        neighbors = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]

        for n_row, n_col in neighbors:
            # if neighbr cell is a unvisited and unblocked valid grid cell,
            # add it to queue and mark as visited
            if (0 <= n_row < rows and 0 <= n_col < cols and grid[n_row, n_col] == 0
                and (n_row, n_col) not in visited):
                queue.append((n_row, n_col))
                visited.add((n_row, n_col))

    return False

    
def create_obstacle_grid(size, density, seed = None):
    """
    Function to generate a grid with random obstacles
    Takes in size(integer), % density of obstacles (float), and optionally random seed (integer, default = None)
    Minimum size is 5. 
    Density is the proportion of cells that are walls (excluding borders). Value must be >= 0 and < 1 (i.e. a valid percentage)
    Start (top left) and goal (bottom righ) cells are always unblocked
    and a path is guaranteed to exist between them
    Random seed allows reproducibility of the grid
    Returns grid (np array), start (tuple) and goal (tuple)
    """
    if size < 5:
        raise ValueError("Grid size must be at least 5")

    if not (0 <= density < 1):
        raise ValueError("Density must be at least 0.0 and less than 1.0")

    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    grid = np.zeros((size, size), dtype = int)

    # Set border cells value = 1 (walls)
    grid[0, :] = 1
    grid[-1, :] = 1
    grid[:, 0] = 1
    grid[:, -1] = 1

    start = (1,1) # start = top left
    goal = (size - 2, size - 2) # goal = bottom right

    # create a list of cells inside the grid excluding borders, start, and goal
    grid_cells = []
    for row in range(1, size - 1):
        for col in range(1, size - 1):
            if (row, col) != start and (row, col) != goal:
                grid_cells.append((row, col))

    # number of obstacle cells = number of cells in the list * density
    num_obstacles = int(len(grid_cells) * density)
    obstacles = random.sample(grid_cells, num_obstacles) # randomly select cells to be obstacles

    # assign value = 1 to obstacle cells
    for row, col in obstacles:
        grid[row, col] = 1

    #check if a path exists between start and goal
    # if not create a path
    while not check_path(grid, start, goal):
        # generate a list of blocked obstacle cells
        blocked = [(row, col) for (row, col) in obstacles if grid[row, col] == 1]
        
        if not blocked:
            break
        
        # pick a random blocked cell and unblock it
        row, col = random.choice(blocked)
        grid[row, col] = 0

    return grid, start, goal 
    
    

