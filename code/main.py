"""
Jharshini Vejaya Kumar
CS5100 Capstone
Main file to run A*/weighted A* with each heuristic
"""
import os
import shutil
import environments
import display
from analysis import (GRID_SIZES, DENSITIES, INSTANCES, run_all, select_instance,
                      display_best_instance, algo_heuristic_medians, save_tables)

def run_open_grid(size):
    """
    Run and display A* on open grid
    """
    print(f"\nOpen Grid ({size} X {size})")
    grid, start, goal = environments.create_open_grid(size) # create open grid
    results = run_all(grid, start, goal) # run all A* searches
    save_tables(f"open_grid_{size}x{size}.xlsx", results)

    # display the grid and results of the searches
    for result in results:
        title = f"Open Grid {size} x {size}: {result['algorithm']} + {result['heuristic']}\n"

        display.display_grid(grid, start, goal, title, result['path'], result['nodes'])


def run_maze_grid(size):
    """
     Run and display A* on maze grid
    """
    print(f"\nMaze Grid ({size} X {size})")
    grid, start, goal = environments.create_maze_grid(size, 21) # create open grid
    results = run_all(grid, start, goal) # run all A* searches
    save_tables(f"maze_grid_{size}x{size}.xlsx", results)
    
    # display the grid and results of the searches
    for result in results:
        title = f"Maze Grid {size} x {size}: {result['algorithm']} + {result['heuristic']}\n"

        display.display_grid(grid, start, goal, title, result['path'], result['nodes'])

def run_obstacle_grid(size, density):
    """
    Create 30 instances of random obstacle grid and run all A* searches on each grid
    Select and display the best instance - the instance that best approximates the median results
    across all instances
    This is to control for extremes in results: eg extremely poor performance due to a
    particularly bad random grid instance or extremely good performance due to a particularly
    good random grid instance
    """
    print(f"\nRandom Obstacle Grid ({size} x {size}), density = {density}")
    
    instances = []
    for i in range(INSTANCES):
        grid, start, goal = environments.create_obstacle_grid(size, density, i) # create grid instance
        results = run_all(grid, start, goal) # run A* on the instance

        instance_dict = {"instance": i, "grid": grid, "start": start, "goal": goal, "results": results}
        instances.append(instance_dict)

    median_results = algo_heuristic_medians(instances) # compute medians for each A* + heuristic
    best_instance = select_instance(instances) # find and select the best instance
    
    if best_instance is not None:
        save_tables(f"random_obstacle_{size}x{size}_{density}.xlsx", best_instance["results"],
                    median_results)
        display_best_instance(best_instance, size, density)

# Function to delete previous results and recreate results folder
def results_folder_setup():
    """
    Deletes existing results folder and creates a new one.
    Results folder is in the same directory and stores the images of the grids
    """
    if os.path.exists("results"):
        shutil.rmtree("results") # delete the folder

    os.makedirs("results")       
    
def main():

    results_folder_setup() # set up folder to store results (grid display images)

    # Run the searches on the grids
    for size in GRID_SIZES:
        run_open_grid(size)
        run_maze_grid(size)
        
        for density in DENSITIES:
            run_obstacle_grid(size, density)

if __name__ == "__main__":
    main()
        
