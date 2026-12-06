# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 15:14:58 2026

@author: tianf
"""
import numpy as np
import maze_env as me
import Legal_path_checker as lpc


def start_solver (n=7,seed= None, loop_probability =0, ):
    
    maze, start = me.make_maze(n=n,seed=seed,loop_probability=loop_probability)
    
    #solver logic, importing from different file. returns path =np.array() of shape (rows,2)
    path = None #solver that returns a path
    
    
    #checks if given solution/path is valid
    if path != None and lpc.legal_path(path=path) == True:
        me.plot_maze(maze=maze, loc=start, path=path)
    else:
        return print('Solver did not find a solution'), me.plot_maze(maze=maze, loc=start, path=None)