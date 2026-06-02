import numpy as np

# dtype shows the current datatype of an array.
a = np.array([1,2,3])
print(a.dtype)

# astype() converts array elements to another datatype.
a = np.array([1,2,3])
b = a.astype(float)
print(b)