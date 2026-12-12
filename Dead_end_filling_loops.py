# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 22:07:51 2026

@author: tianf
"""

import numpy as np
from maze_env import plot_maze
from maze_env import make_maze
import Legal_path_checker as lpc

#maze parameters for testing purposes
#n=11
#seed = 22324
#loop_probability = 0.2
#maze, start = make_maze(n=n, seed=seed, loop_probability=0.2)
#plot_maze(maze, start)

#maze_exit = lpc.finding_end(maze, n)
#copy_maze= np.copy(maze)





def filling_dead_ends(maze,maze_exit,n,start):
    """
    unchanged
    """
    changed = True
    count = 0
    while True:
        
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


def fill_extra_wall(maze, maze_exit, start,n,random= False):
    """
    When the maze contains loops, this function will ad an wall at the farthest free space
    compared to the maze exit which has two surrounding walls. This should be able to remove
    a loop in the maze. Result is reproducable. It can also be decided to pick a random free space
    that meets the requirement by setting randem to True
    
    parameters
    output:
        maze[a][b] =True, the free space at a,b becomes a wall
    """
   #list to remember free spaces that are surrounded by two walls
    candidates = []

    for row in range(1, n-1):
        for col in range(1, n-1):

            if maze[row][col] == False and not np.array_equal([row, col], start) and not np.array_equal([row, col], maze_exit):
                
                #the neigbouring spaces to the free space
                neighbours = [
                    maze[row-1][col],
                    maze[row+1][col],
                    maze[row][col-1],
                    maze[row][col+1]
                ]
                #checks if the free space has exactly 2 surrounding walls and calculates the distance to the exit
                if sum(neighbours) == 2:

                    distance = abs(row-maze_exit[0]) + abs(col-maze_exit[1])

                    candidates.append((distance, row, col))
                    
    #if no free spaces meet the requiremend, the function returns False               
    if not candidates:
        return False
    
    elif random == True:
            rng = rng = np.random.default_rng()
            integers = rng.integers(0,len(candidates),dtype= int)
            # Kies de cel die het verst van de uitgang ligt
            _, row, col = candidates[integers]

            maze[row][col] = True
            return maze
    else:
        # chooses the free spaces that is farthest away from the exit
        _, row, col = max(candidates)
        maze[row][col] = True
        return maze
    
def fill_extra_wall_T_split(maze, maze_exit, start,n, random=False):
    """
    When the maze contains loops, this function will ad an wall at the farthest free space
    compared to the maze exit which has 1 surrounding walls.It forms a T-shape of free spaces around itself. 
    This should be able to remove a loop in the maze. 
    Result is reproducable. It can also be decided to pick a random free space
    that meets the requirement by setting randem to True
    
    parameters
    output:
        maze[a][b] =True, the free space at a,b becomes a wall
    
    """
    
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
    
    elif random == True:
            rng = rng = np.random.default_rng()
            integers = rng.integers(0,len(candidates),dtype= int)
        
            #chooses a random free space that meets the requiremnt
            _, row, col = candidates[integers]

            maze[row][col] = True
            return maze
    else:
         # chooses the free spaces that is farthest away from the exit
         _, row, col = max(candidates)
         maze[row][col] = True
         return maze



def creating_path(maze,maze_exit,start,n):
    """
    Simple algoritme that will move to the available spaces after each itteration that the freespaces 
    have been filled
    
    output:
    path, np.array or None, gives a np.array if there is a path from the start to exit,
    if it can't find a path to the exit it will return None'
    """
    
    row = start[0]
    colum = start[1]
    path = [[0,0],[row,colum]]
    count2 = 0
   

    while count2<n**2:
        count2+=1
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

 



def algoritme_corner_wall(maze, maze_exit, start, n,loop_probability,seed):
   """
   The function that repeatedly calls for filling dead spaces, seeks a valid path, fill in wall
   until it finds a path or it runs out of tries and not found any viable path to the exit.
   results are reproducable because there is no random behaviour
   
   output:
   path, np.array[], or None
   """
   for i in range(int(np.floor(n/2))):
        
        filling_dead_ends(maze, maze_exit,n,start)

        path = creating_path(maze, maze_exit, start, n)
        
        if path is not None:
            return path
        
        #fills in the freespace that is farthes away from the exit and has two surrounding walls
        result = fill_extra_wall(maze, maze_exit, start,n)

        if result is False:
            #print("Geen oplossing gevonden")
            return None
        
   #print("Maximum aantal pogingen bereikt")
   return None
    

#(maze,start,n,maze_exit,loop_probability
def algoritme_T_fill(maze, start,n,maze_exit, loop_probability,seed):
    """
    The function that repeatedly calls for filling dead spaces, seeks a valid path, 
    fill in a free space with an T-shape wall.
    until it finds a path or it runs out of tries and not found any viable path to the exit.
    output is reproduceable because the farthest away T-shape from the exit
    
    
    output:
    path, array or None 
    """
        

    for i in range(int(np.floor(n/2))):

            filling_dead_ends(maze, maze_exit,n,start)

            path = creating_path(maze, maze_exit, start, n)
            
            if path is not None:
                return path

            result = fill_extra_wall_T_split(maze, maze_exit, start,n)

            if result is False:
                
                return None
        
    
    return None
    


def algoritme_random_wall(n,seed,loop_probability,maze,maze_exit,start):
    """
    The function that repeatedly calls for filling dead spaces, seeks a valid path, fill in a random wall
    until it finds a path or it runs out of tries and not found any viable path to the exit.
    results are random because there is a random behaviour where the wall will be placed.
    This function will therefore try mulitiple times from the begin state of the maze.
    
    output:
    path, np.array[], or None , output can be random from run to run
    """
    maze, start = make_maze(n, seed, loop_probability)
    maze_exit = lpc.finding_end(maze, n)
    
    for j in range(0,3):
        maze, start = make_maze(n, seed, loop_probability)
        
        for i in range(int(np.floor(n/2))):

            filling_dead_ends(maze, maze_exit,n,start)

            path = creating_path(maze, maze_exit, start, n)
            
            if path is not None:
                return path
            
            result = fill_extra_wall(maze, maze_exit, start,n,random=True)
            
            if result is False:
                break
            
    
    return None


def algoritme_T_fill_random(n,seed, loop_probability,maze,maze_exit,start):
    """
    The function that repeatedly calls for filling dead spaces, seeks a valid path, 
    fill in a free space with an T-shape wall.
    until it finds a path or it runs out of tries and not found any viable path to the exit.
    output is random because an random T-shape free space will be filled in. 
    This function will therefore try mulitiple times from the begin state of the maze.
    
    output:
    path, array or None 
    """
    maze, start = make_maze(n,seed,loop_probability)
    maze_exit = lpc.finding_end(maze, n)
    
    #how many times the maze gets rebuild to try agian with random wall placement
    for j in range(0,3):
    
        #rebuilding the maze after filling it up and not finding a path
        maze, start = make_maze(n,seed,loop_probability)
        
        #how many repetetions of filling dead ends, seeking path, fil in radomly a T-shaped free space
        for i in range(int(np.floor(n/2))):

            filling_dead_ends(maze,maze_exit,n,start)

            path = creating_path(maze, maze_exit, start, n)
            
            #checks if the created path exisit
            if path is not None:
                return path
            
            result = fill_extra_wall_T_split(maze, maze_exit, start,n,  random=True)
            
            #stops the sequence if no new wall was placed
            if result is False:
                #print("Geen oplossing gevonden")
                return None
        
    #print("Maximum aantal pogingen bereikt")
    return None








def shortest_route():
    """
    Function to find the shortest over multiply runs of algoritmes that has randomness.
    Will take the shortest route of 3 seperate runs. If a run returns None,
    it will not be compared for the shortest route
    """
    routes = []
    for i in range(0,3):
        path = algoritme_random_wall(n, seed, loop_probability)      
        if path is not None:
            routes.append(path)
    shortes_route =  min(routes, key=lambda x: x.shape[0])
    return shortes_route