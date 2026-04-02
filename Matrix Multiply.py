# -*- coding: utf-8 -*-
"""
Created on Wed Jun 18 18:50:04 2025

@author: XSY
"""

def matrix_multiply(A,B):
    m = len(A)
    n = len(B)
    l = len(B[0])
    
    C = [[0 for _ in range(l)]for _ in range(m)]
    
    for i in range(m):
        for j in range(l):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C

A = [[1, 2, 3], [4, 5, 6]]
B = [[7, 8], [9, 10], [11, 12]]
C = matrix_multiply([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]])
print(C)

import numpy as np
A_np = np.array(A)
B_np = np.array(B)
c_np = np.matmul(A_np, B_np)
print(c_np)
 