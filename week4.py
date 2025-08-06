#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jul 19 15:31:27 2025

@author: harvey
"""

# Numpy arrays

import numpy as np
#£u = np.linspace(1,10,10)
#numpyarray = np.zeros((5,10), dtype = np.float64)

#for i in range(5):
 #   for j in range(10):
  #      numpyarray[i,j] 
        
#print('my numpy arrary is =',numpyarray)

x = np.linspace(0.0,np.pi/2,11)
y = 5 + x**2

z = np.cos(x)

z[0:3] = (np.sin(1), 2, 1) # Z array now has the 1, 2, 

v = np.zeros_like(x)  # create the same matrix/numpy array as x by using the _like()
x[1] = 100  # so x changes but v doesn't 