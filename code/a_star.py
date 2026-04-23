"""
Jharshini Vejaya Kumar
CS 5100 Capstone
A* Search
"""
import heapq

# function to return neighbor cells/nodes in the grid for A*
def get_neighbors(grid, node):
    """
    Function takes in the grid (np array) and node ((row, col) tuple)
    Returns list of 8-directional (up, down, left, right, diagonals) neighbors of the node
    For use in Chebyshev heuristic
    """
    row, col = node
    rows, cols = grid.shape

    # create a list of possible moves (up, down, left, right, diagonals)
    moves = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1),
             (row - 1, col - 1), (row - 1, col + 1), (row + 1, col + 1), (row + 1, col - 1)]

    neighbors = [] # initialize list of neighbors
    for neighbor_row, neighbor_col in moves:
        # check that potential move yields coordinates that are within bounds
        if 0 <= neighbor_row < rows and 0 <= neighbor_col < cols:

            # if move is diagonal and horizontal/vertical adjacent cells of the neighbor
            # is awall, skip  to prevent diagonal movement through walls
            if abs(neighbor_row - row) == 1 and abs(neighbor_col - col) == 1:
                if grid[row, neighbor_col] == 1 or grid[neighbor_row, col] == 1:
                    continue
                    
            # if cell is not wall, append to neighbors list
            if grid[neighbor_row, neighbor_col] == 0:
                neighbors.append((neighbor_row, neighbor_col))

    return neighbors

def reconstruct_path(current, previous):
    """
    Helper function to reconstruct solution path found by A*
    Takes in the current node and dictionary storing the nodes previously visited along the path
    """
    path = [current] 

    #backtrack from the current node to find the path
    while current in previous:
        current = previous[current]
        path.append(current)
        
    path.reverse() # reverse the list to get path from start -> current
    return path

def a_star(grid, start, goal, heuristic, epsilon = 1.0):
    """
    Function for A* search/weighted A* search
    Takes in the grid (np array), start cell (tuple), goal cell (tuple), heuristic function,
    the neighbor function, and optionally epsilon for weighted A* (float, default = 1.0 for regular A*).
    For weighted A*, epsilon must be > 1
    Returns the solution path(list) and expanded/explored nodes (set)
    """
    if epsilon < 1.0:
        raise ValueError("Epsilon must be >= 1.0")

    g_start = 0
    f_start = g_start + (epsilon * heuristic(start, goal))
    frontier = []
    previous = {}
    explored = set()
    g_values = {start: g_start}

    heapq.heappush(frontier, (f_start, g_start, start)) # priority queue

    # while frontier is not empty
    while frontier:
        # remove highest priority node from frontier
        f_current, g_current, current = heapq.heappop(frontier)

        # if already explored, skip
        if current in explored:
            continue

        # else add to explored
        explored.add(current)

        # if current cell is goal cell, return
        if current == goal:
            return reconstruct_path(current, previous), explored

        # generate neighbors
        neighbors = get_neighbors(grid, current)

        for neighbor in neighbors:
            g_updated = g_current + 1 # +1 step

            if neighbor not in g_values or g_updated < g_values[neighbor]:
                g_values[neighbor] = g_updated # updated g_value for the neighbor
                previous[neighbor] = current # add current to previous for pathfinding
                f_updated = g_updated + (epsilon * heuristic(neighbor, goal)) # compute f(neighbor)
                heapq.heappush(frontier, (f_updated, g_updated, neighbor)) # add to frontier

    return None, explored

