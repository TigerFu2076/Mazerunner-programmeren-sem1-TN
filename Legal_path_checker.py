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
    
    
    allowed_moves = {
            "up": np.array([0, -1]),
            "down": np.array([0, 1]),
            "left": np.array([-1, 0]),
            "right": np.array([1, 0])
                    }

    for step_i in range (0,len(path)-1):
        
            movement = path[step_i+1]- path[step_i]
            move = any(np.array_equal(movement, allowed) for allowed in allowed_moves.values())
            
            if move == False:
                return False
    
    return True
      
