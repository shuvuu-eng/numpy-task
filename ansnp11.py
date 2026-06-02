import numpy as np

# a[:,1] is used for a 2D array (row and column indexing). A 1D array has only one axis.

# 2D array
a = np.array([10,20,30,40])
print(a[:,1])
# correct slicing for 1D array
a = np.array([10,20,30,40])
print(a[1])      
print(a[1:3])