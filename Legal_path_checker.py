# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 12:17:00 2026

@author: tianf
"""
import numpy as np




def finding_end(maze, n):
    """
    function to find the exit of the maze.
    
    parameter:
    maze, the created maze 
    n, the dimension of the maze
    
    output: 
    maze_exit, array, the location of the exit
    """
    
    #checks the maze exit at the top and bottom of the maze
    for columns in range(0, n-1):
        if maze[0,columns] == False:
            maze_exit = np.array([0,columns])
            return maze_exit
        if maze[n-1,columns] == False:
            maze_exit = np.array([n-1,columns])
            return maze_exit
    
    #checks the maze exit at the left and right side of the maze
    for rows in range(0,n-1):
        if maze[rows,0] == False:
            maze_exit = np.array([rows,0])
            return maze_exit
        if maze[rows,n-1] == False:
            maze_exit = np.array([rows,n-1])
            return maze_exit
    

def legal_path (path,start,maze,n): 
    """
    Function that check if the found path is legal or not.
    it checks:
         if the moves are allowed (are up,down,left and right)
         if the starting position of path and the maze start matches
         if the ending position of path and the maze exit matches
         if the taken path does not go through a wall
    
    parameter:
    path, np.array shape [rows, 2], the found path from the solver
    start, array[a,b], the starting position
    maze, array , the maze
    n, integer, the dimension of the maze
    
    output:
    boleon, True or False.  When False, the given path contains a illegal move
                            When True all moves are legal
    """
    
    #determines the exit position of the maze
    maze_exit = finding_end(maze, n)
    
    #check if the first position of path matches the starting position in the maze
    if  not np.array_equal(path[0], start):
        return False
    
    #check if the last poisition of patch machtes the maze_exit potistion
    if not np.array_equal(path[-1], maze_exit):
        return False
    
    
    
    #the allowed moves
    allowed_moves = {
            "up": np.array([0, -1]),
            "down": np.array([0, 1]),
            "left": np.array([-1, 0]),
            "right": np.array([1, 0])
                    }
    #goes through every step taken (thus  number of steps = len(path)-1)
    for step_i in range (0,len(path)-1):
            
            #checking if the current position is a wall
            wall_at_cell = maze[path[step_i,0]][path[step_i,1]]
            
            if wall_at_cell ==True:
                return False
            
            
            #checking if the taken step is an allowed move
            movement = path[step_i+1] - path[step_i]
            
            #checks if the made move is in the allowed_moves dictionary, gives True or False
            move = any(np.array_equal(movement, allowed) for allowed in allowed_moves.values())
            
            #if the made move was illegal, the function stops and returns False
            if move == False:
                return False
    
    return True
      
