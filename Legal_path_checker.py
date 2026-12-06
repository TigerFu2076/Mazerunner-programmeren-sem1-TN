# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 12:17:00 2026

@author: tianf
"""
import numpy as np






def legal_path (path): 
    """
    Function that check if the found path is legal or not.
    allowed moves are up,down,left and right
    
    parameter:
    path, np.array shape [rows, 2], the found path from the solver
    
    output:
    boleon, True or False.  When False, the given path contains a illegal move
                            When True all moves are legal
    
    
    """
    
    #the allowed moves
    allowed_moves = {
            "up": np.array([0, -1]),
            "down": np.array([0, 1]),
            "left": np.array([-1, 0]),
            "right": np.array([1, 0])
                    }
    #goes through every step taken (thus  number of steps = len(path)-1)
    for step_i in range (0,len(path)-1):
            
            #looks in what direction and size of the step that was made
            movement = path[step_i+1]- path[step_i]
            
            #checks if the made move is in the allowed_moves dictionary, gives True or False
            move = any(np.array_equal(movement, allowed) for allowed in allowed_moves.values())
            
            #if the made move was illegal, the function stops and returns False
            if move == False:
                return False
    
    return True
      
