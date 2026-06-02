import numpy as np

# Python List
# Can store different data types.
# Slower in numerical operations.
# Uses more memory.
# Does not support vectorized operations directly.
# Used for general-purpose programming.
list1 = [1, 2, 3, 4]

# NumPy Array
# Usually stores the same data type.
# Faster in numerical operations.
# Uses less memory.
# Supports vectorized operations.
# Used for scientific and numerical computing.
arr1 = np.array([1, 2, 3, 4])

# Multiply by 2
print("List:", list1 * 2)
print("Array:", arr1 * 2)