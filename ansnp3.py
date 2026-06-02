import numpy as np

original_array = np.arange(1, 13)
print("Original Array:", original_array)

shape_3_4 = original_array.reshape(3, 4)
print("\nReshaped to (3, 4):")
print(shape_3_4)

shape_2_6 = original_array.reshape(2, 6)
print("\nReshaped to (2, 6):")
print(shape_2_6)

shape_2_3_2 = original_array.reshape(2, 3, 2)
print("\nReshaped to (2, 3, 2):")
print(shape_2_3_2)