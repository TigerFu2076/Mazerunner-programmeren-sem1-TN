# -*- coding: utf-8 -*-
"""
Created on Sat Dec 12 20:55:15 2026

@author: tianf
"""

import Dead_end_filling as deef
import time
import numpy as np
import maze_env as me
import Legal_path_checker as lpc
import matplotlib.pyplot as plt
import Dead_end_filling_loops as deefl


import os
from concurrent.futures import ProcessPoolExecutor, as_completed

def performance_test(name =None, loop_probability = 0, n_th_maze_size = 101):
    size_maze_n = np.arange(start=7,stop=n_th_maze_size+2, step= 2)
    t_averaged = []
    rng = rng = np.random.default_rng()
    faill_count = 0
    
    for n in size_maze_n:
        time_for_n = []
        print(n)
        for averaged in range(0,5):
            
            seed = rng.integers(0,99999)
            maze, start = me.make_maze(n=n, seed=seed, loop_probability=loop_probability)
            t_start = time.perf_counter()
            
            maze_exit = lpc.finding_end(maze=maze, n=n)
            path = deef.dead_end_filling(maze=maze,start=start,n=n,maze_exit=maze_exit,loop_probability=loop_probability)
            if lpc.legal_path(path, start, maze, n) == True:
                t_end = time.perf_counter()
                time_for_n.append(t_end-t_start)
            else:
                faill_count +=1
            
        time_for_n = np.array(time_for_n)
        t_averaged.append(np.average(time_for_n))
    t_averaged = np.array(t_averaged)
    
    fig, ax = plt.subplots()
    
    ax.plot(size_maze_n, t_averaged,'o')

   

    plt.show()
    



# -*- coding: utf-8 -*-
"""
Performance test met multiprocessing
"""




def select_strategy(name):
    """
    Function that selects which algoritme should be used to solve the maze.
    
    Parameter:
    name, str, the name of the algoritme used
    
    output:
    name of algoritme, 
    """

    if name == "dead_end_filling":
        return deef.dead_end_filling 

    elif name == "T_fill":
        return deefl.algoritme_T_fill   #has no loop_probability

    elif name == "random corner wall":
        return deefl.algoritme_random_wall

    elif name == "T_fill_random":
        return deefl.algoritme_T_fill_random

    elif name == "corner wall":
        return deefl.algoritme_corner_wall

    else:
        raise ValueError(f"Onbekende strategie: {name}")

# ---------------------------------------------------------
# Functie die één maze-grootte test
# ---------------------------------------------------------


def test_one_maze_size(args):
    """
    Function that is runned to calculate the average time of the algoritme to 
    solve the maze for an n-sized maze. If the algoritme does not find a legal
    path, then that time will not be considered for the average.
    This function also determines the succes rate of the algoritme
    
    parameter:
    args, mulltiple variables that corresponds to :name, n, loop_probability, seeds
    
    output: 
     name, string, name of the used algoritme
     n, integer, size of the maze
     average_time, float, the average time for the algoritme to solve the maze
     std_time, float, the standard deviation of multiple solve time
     faill_count, integer, how many times the algoritme failled to solve the maze
     success_rate, float, how many times the algoritme solved the maze devided by total runs
     
    """
    name, n, loop_probability, seeds = args

    time_for_n = []
    faill_count = 0

    algorithm = select_strategy(name)

    for seed in seeds:

        maze, start = me.make_maze(
            n=n,
            seed=seed,
            loop_probability=loop_probability
        )

        maze_exit = lpc.finding_end(
            maze=maze,
            n=n
        )

        t_start = time.perf_counter()

        path = algorithm(
            maze=maze,
            start=start,
            n=n,
            maze_exit=maze_exit,
            loop_probability=loop_probability,
            seed=seed
        )

        t_end = time.perf_counter()

        if path is not None and lpc.legal_path(path, start, maze, n):
            time_for_n.append(t_end - t_start)

        else:
            faill_count += 1

    # Bereken gemiddelde uitvoeringstijd
    if len(time_for_n) > 0:
        average_time = np.mean(time_for_n)
        std_time = np.std(time_for_n)
    else:
        average_time = np.nan
        std_time = np.nan

    # Bereken succesratio
    success_rate = (
        len(time_for_n) / len(seeds)
    ) * 100

    return (
        name,
        n,
        average_time,
        std_time,
        faill_count,
        success_rate
    )



# ---------------------------------------------------------
# Hoofdfunctie: parallelle performance test
# ---------------------------------------------------------

def performance_test_2(
    name=None,
    loop_probability=0,
    n_th_maze_size=101,
    number_of_measurements=5,
    max_workers=4
):

    size_maze_n = np.arange(
        start=7,
        stop=n_th_maze_size + 2,
        step=2
    )

    rng = np.random.default_rng()

    tasks = []

    for n in size_maze_n:

        seeds = rng.integers(
            0,
            99999,
            size=number_of_measurements
        )

        tasks.append(
            (name, n, loop_probability, seeds)
        )

    
    # Resultaten verzamelen
    results = []

    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        
        futures = [
            executor.submit(test_one_maze_size, task)
            for task in tasks
            ]

        for future in as_completed(futures):

            result = future.result()
            results.append(result)

            (
                name_result,
                n,
                average_time,
                std_time,
                faill_count,
                success_rate
                ) = result

           
    # Resultaten sorteren
    results.sort(key=lambda x: x[1])

    size_maze_n = np.array([r[1] for r in results])
    t_averaged = np.array([r[2] for r in results])
    t_std = np.array([r[3] for r in results])
    faill_count = np.array([r[4] for r in results])
    success_rate = np.array([r[5] for r in results])
    
    fig, (ax1,ax2) = plt.subplots(1,2)
    
    ax1.errorbar(
        size_maze_n,
        t_averaged,
        yerr=t_std,
        fmt='o',
        capsize=4
    )
    
    ax1.set(xlabel="Maze size (n)" ,
            ylabel= "Execution time (s)",
            title=f'Performance test of {name}'    
            )
    ax1.grid()
    

    ax2.plot(
        size_maze_n,
        success_rate,
        'o'  )
    ax2.set(xlabel="Maze size (n)"  ,
            ylabel="Success rate (%)" ,
            ylim= (0,110))
    
    ax2.grid()
    
    plt.show()


# ---------------------------------------------------------
# Start het programma
# ---------------------------------------------------------
#strategy names:
#   "dead_end_filling"
#   "T_fill"
#   "random corner wall"
#   "T_fill_random"
#   "corner wall"
if __name__ == "__main__":

    performance_test_2(name="dead_end_filling",
       n_th_maze_size=21,
       loop_probability=0.2,
        number_of_measurements=10,
        max_workers=4
    )

    
    