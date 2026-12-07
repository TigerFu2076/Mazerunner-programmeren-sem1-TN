# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 22:07:51 2026

@author: tianf
"""

import numpy as np
from maze_env import plot_maze
from maze_env import make_maze
from numpy.typing import NDArray
import Legal_path_checker as lpc
n=11
seed = 12321
loop_probability =0,2
maze, start = make_maze(n=n, seed=seed, loop_probability=0.2)
plot_maze(maze, start)

maze_exit = lpc.finding_end(maze, n)
copy_maze= np.copy(maze)


def filling_dead_ends(maze,n,maze_exit):
    
    changed = True
    count = 0
    for count in range(0,1000):
        
        changed = False
    
        for row in range(1, n-1):
            for col in range(1, n-1):
                
                if maze[row][col] == False and  not np.array_equal([row, col], start):
                    
                    neighbours = [
                        maze[row-1][col],
                        maze[row+1][col],
                        maze[row][col-1],
                        maze[row][col+1]
                        ]
                    
                    if sum(neighbours) == 3:
                        maze[row][col] = True
                        changed = True

        if not changed:
            break


def fill_extra_wall(maze, maze_exit, start,n):

   
    candidates = []

    for row in range(1, n-1):
        for col in range(1, n-1):

            if maze[row][col] == False and not np.array_equal([row, col], start) and not np.array_equal([row, col], maze_exit):

                neighbours = [
                    maze[row-1][col],
                    maze[row+1][col],
                    maze[row][col-1],
                    maze[row][col+1]
                ]

                if sum(neighbours) == 2:

                    distance = abs(row-maze_exit[0]) + abs(col-maze_exit[1])

                    candidates.append((distance, row, col))

    if not candidates:
        return False

    # Kies de cel die het verst van de uitgang ligt
    _, row, col = max(candidates)

    maze[row][col] = True
    return maze
    




def creating_path(maze,maze_exit,start,n):
    row = start[0]
    colum = start[1]
    path = [[0,0],[row,colum]]
    count2 = 0
   

    while True and count2<100:
        count2+=1
       
        if np.array_equal(path[-1],maze_exit):
            path.pop(0)
            path= np.array(path)
            return path
            
        elif maze[row + 1][colum] == False and [row + 1, colum] not in path:
            row += 1
            path.append([row, colum])
            
        elif maze[row - 1][colum] == False and [row - 1, colum] not in path:
            row -= 1
            path.append([row, colum])

        elif maze[row][colum + 1] == False and [row, colum + 1] not in path:
            colum += 1
            path.append([row, colum])
            
        elif maze[row][colum - 1] == False and [row, colum - 1] not in path:
            colum -= 1
            path.append([row, colum])

        else:
            break

 
    


def algoritme(maze, maze_exit, start, n):
   
    for i in range(10):

        filling_dead_ends(maze, n, maze_exit)

        path = creating_path(maze, maze_exit, start, n)
        plot_maze(maze=maze, loc=start, path=path)
        if path is not None:
            return plot_maze(maze=maze, loc=start, path=path)

        result = fill_extra_wall(maze, maze_exit, start)

        if result is False:
            print("Geen oplossing gevonden")
            return None
        
        print("Maximum aantal pogingen bereikt")
        return None
    
def algoritme_random_wall(maze, maze_exit, start, n):
    n=11
    maze, start = make_maze(n=n, seed=9321, loop_probability=0.2)
    maze_exit = lpc.finding_end(maze, n)
    for j in range(0,3):
        n=11
        maze, start = make_maze(n=n, seed=9321, loop_probability=0.2)
        
        for i in range(10):

            filling_dead_ends(maze, n, maze_exit)

            path = creating_path(maze, maze_exit, start, n)
            
            if path is not None:
                return plot_maze(maze=maze, loc=start, path=path)
            
            result = fill_extra_wall_random(maze, maze_exit, start)
            
            if result is False:
                print("Geen oplossing gevonden")
                break
            
    print("Maximum aantal pogingen bereikt")
    return None

def algoritme_T_fill(maze, maze_exit, start, n):
    n=11
    maze, start = make_maze(n=n, seed=10321, loop_probability=0.2)
    maze_exit = lpc.finding_end(maze, n)
    print(maze_exit)
    for j in range(0,3):
        n=11
        maze, start = make_maze(n=n, seed=10321, loop_probability=0.2)
        for i in range(6):

            filling_dead_ends(maze, n, maze_exit)

            path = creating_path(maze, maze_exit, start, n)
            plot_maze(maze=maze, loc=start, path=path)
            if path is not None:
                return plot_maze(maze=maze, loc=start, path=path)

            result = fill_extra_wall_T_split(maze, maze_exit, start)

            if result is False:
                print("Geen oplossing gevonden")
                return None
        
    print("Maximum aantal pogingen bereikt")
    return None
    

def algoritme_T_fill_random(maze, maze_exit, start, n):
    n=11
    maze, start = make_maze(n=n, seed=12321, loop_probability=0.2)
    maze_exit = lpc.finding_end(maze, n)
    
    for j in range(0,3):
        n=11
        maze, start = make_maze(n=n, seed=12321, loop_probability=0.2)
        for i in range(6):

            filling_dead_ends(maze, n, maze_exit)

            path = creating_path(maze, maze_exit, start, n)
            
            if path is not None:
                return path

            result = fill_extra_wall_T_split_random(maze, maze_exit, start)

            if result is False:
                print("Geen oplossing gevonden")
                return None
        
    print("Maximum aantal pogingen bereikt")
    return None

def fill_extra_wall_random(maze, maze_exit, start):

    n = len(maze)
    candidates = []

    for row in range(1, n-1):
        for col in range(1, n-1):

            if maze[row][col] == False and not np.array_equal([row, col], start) and not np.array_equal([row, col], maze_exit):

                neighbours = [
                    maze[row-1][col],
                    maze[row+1][col],
                    maze[row][col-1],
                    maze[row][col+1]
                ]

                if sum(neighbours) == 2:

                    distance = abs(row-maze_exit[0]) + abs(col-maze_exit[1])

                    candidates.append((distance, row, col))

    if not candidates:
        return False
    rng = rng = np.random.default_rng()
    integers = rng.integers(0,len(candidates),dtype= int)
    # Kies de cel die het verst van de uitgang ligt
    _, row, col = candidates[integers]

    maze[row][col] = True
    return maze

def fill_extra_wall_T_split(maze, maze_exit, start):

    n = len(maze)
    candidates = []

    for row in range(1, n-1):
        for col in range(1, n-1):

            if maze[row][col] == False and np.array_equal([row, col], start)== False and np.array_equal([row, col], maze_exit)== False:

                neighbours = [
                    maze[row-1][col],
                    maze[row+1][col],
                    maze[row][col-1],
                    maze[row][col+1]
                    ]
               
                if sum(neighbours) == 1:

                    distance = abs(row-maze_exit[0]) + abs(col-maze_exit[1])

                    candidates.append((distance, row, col))
    
    if not candidates:
        return False

    # Kies de cel die het verst van de uitgang ligt
    _, row, col = max(candidates)

    maze[row][col] = True
    return maze

def fill_extra_wall_T_split_random(maze, maze_exit, start):

    n = len(maze)
    candidates = []

    for row in range(1, n-1):
        for col in range(1, n-1):

            if maze[row][col] == False and np.array_equal([row, col], start)== False and np.array_equal([row, col], maze_exit)== False:

                neighbours = [
                    maze[row-1][col],
                    maze[row+1][col],
                    maze[row][col-1],
                    maze[row][col+1]
                    ]
               
                if sum(neighbours) == 1:

                    distance = abs(row-maze_exit[0]) + abs(col-maze_exit[1])

                    candidates.append((distance, row, col))
    
    if not candidates:
        return False
    
    rng = rng = np.random.default_rng()
    integers = rng.integers(0,len(candidates),dtype= int)
    # Kies de cel die het verst van de uitgang ligt
    _, row, col = candidates[integers]

    maze[row][col] = True
    return maze

def shortes_route():
    routes = []
    for i in range(0,3):
        path = algoritme_T_fill_random(maze, maze_exit, start, n)
        if path is not None:
            routes.append(path)
    shortes_route =  min(routes, key=lambda x: x.shape[0])
    return plot_maze(copy_maze, loc=start, path=shortes_route)