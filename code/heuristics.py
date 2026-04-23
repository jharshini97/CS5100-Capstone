"""
Jharshini Vejaya Kumar
CS5100 Capstone
Heuristic functions for A* search
"""
import math

def manhattan_dist(current, goal):
    """
    Function to compute Manhattan distance between current node and goal
    Takes in the coordinates of the current node (tuple) and goal node (tuple)
    Returns manhattan distance (float)
    """
    # h(n) = |x_1 - X_2| + |y_1 - y_2|
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

def euclidean_dist(current, goal):
    """
    Function to compute euclidean distance between current node and goal
    Takes in the coordinates of the current node (tuple) and goal node (tuple)
    Returns euclidean distance (float)
    """
    # h(n) = sqrt((x_1 - x_2)^2 + (y_1 - y_2)^2)
    return math.sqrt((current[0] - goal[0]) ** 2 + (current[1] - goal[1]) ** 2)

def chebyshev_dist(current, goal):
    """
    Function to compute chebyshev distance between current node and goal
    Takes in the coordinates of the current node (tuple) and goal node (tuple)
    Returns chebyshev distance (float)
    """
    # h(n) = max(|x_1 - x_2|, |y_1 - y_2|)
    return max(abs(current[0] - goal[0]), abs(current[1] - goal[1]))
