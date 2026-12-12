# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 18:11:30 2026

@author: tianf
"""

import numpy as np
from maze_env import plot_maze
from maze_env import make_maze
import Legal_path_checker as lpc


"""
Pseudo code dead end filling strategy:
 while the maze has changed:
    set changed to false
    for all spaces in the playable maze (n-1xn-1)
        identify adjacent spaces of an free space (space that is not a wall)
        checks how many of those adjacent spaces are walls
            if there are 3 walls adjacent to the free space:
                replace the free space with a wall
                set changed to True
            else:
                nothing happens
return the maze with all dead ends filled

Seeking a path in the resulted maze from the start to end:
    first position in path is equal to start position
    while step <n^2
         if down space is open and not visited before in path:
             add to path
        elif up space and not visited before in path:
            add to path
        elif right ...
        elif left  ...
        if last position in path is equal to maze exit 
            return path
"""


#testing values
#n=11
#maze, start = make_maze(n=n, seed=22322, loop_probability=0) 
#plot_maze(maze, start)
#loop_probability =0
#maze_exit = lpc.finding_end(maze, n)
#copy_maze= np.copy(maze)

def dead_end_filling(maze=maze,start=start,n=n,maze_exit=maze_exit,loop_probability =loop_probability):
    """
    Algoritme according to dead end filling method. The algoritme fills 
    free space that is surrounded by three walls. It keeps filling spaces until 
    an itteration has not filled up a free space with a wall. At that point a path from start 
    to end is made.
    For mazes containing loops it can fail to find a path from 
    start to end, for that reason this algorithme will not 
    try mazes that has a chance to have loops. For none loop mazes succes rate is 100%
    
    parameters: 
    maze, 2d array, the maze that is being solved
    start, array[a,b], the starting position
    n, integer, dimension of the maze
    maze_exit, array[a,b], position of the exit if the maze
    loop_probability, float, chances for loops in the generated maze
    
    output:
    path, np.array form (steps,2), the path that leads to the exit of the maze
    
    """
    
    #checks if the generated maze could contain loops
    if loop_probability == None or loop_probability> 0:
        return print('Can not solve mazes with loops') #algoritme gives up with mazes that can have loops
    
    changed = True
    count = 0
    #the while loop to fill in free spaces that has 3 walls neibouring it, 
    #until no changes are made to the maze
    while changed == True:   
        
        changed = False
        #going through every space that is within the playable maze
        for row in range(1, n-1):
            for col in range(1, n-1):

                if maze[row][col] == False and  not np.array_equal([row, col], start):

                    neighbours = [
                        maze[row-1][col],
                        maze[row+1][col],
                        maze[row][col-1],
                        maze[row][col+1]
                    ]
                    #checks if the free space has 3 walls surrounding it
                    if sum(neighbours) == 3:
                        maze[row][col] = True   #changes the free space to a wall
                        changed = True

        if not changed:
            break

    #creating the path from the start to the end
    row = start[0]
    colum = start[1]
    path = [[0,0],[row,colum]]
    steps = 0
   

    while steps <n**2:
        steps +=1
        #checks if the last step is at the exit of the maze
        if np.array_equal(path[-1],maze_exit):
            path.pop(0)
            path= np.array(path)
            return path
        
        #checking for the first available free space to move which has not been visited before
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

#path= dead_end_filling(maze=maze,start=start,n=n,maze_exit=maze_exit,loop_probability =loop_probability)