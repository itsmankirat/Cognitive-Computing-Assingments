import numpy as np

#1
temperature = np.array([25, 28, 31, 35, 38, 27, 33, 40])
corrected_temperature = temperature + 2
print(corrected_temperature)

fahrenheit = (9/5) * corrected_temperature + 32
print(fahrenheit)

print(corrected_temperature[corrected_temperature > 32])
print(np.sum(corrected_temperature > 32))
print("Vectorization performs operations on complete arrays directly and Boolean indexing filters required values without writing explicit loops")

#2
steps = np.array([[5000, 6200, 7100], [8000, 7500, 9000], [4500, 5100, 4800], [9000, 8500, 9500]])
print(np.sum(steps))
print(np.mean(steps))
print(np.max(steps))
print(np.min(steps))
print(np.sum(steps, axis=0))
print(np.sum(steps, axis=1))

position = np.unravel_index(np.argmax(steps), steps.shape)
print(position)

#3
original = np.array([1, 2, 3, 4, 5, 6])
subset = original[1:5]
subset[0] = 999
print(original)
print(subset)

copy_subset = original[1:5].copy()
copy_subset[0] = 500
print(original)
print(copy_subset)

matrix = np.arange(1, 13).reshape(3,4)
print(matrix)
print(matrix[0])
print(matrix[-1])
print(matrix[:,1])
print(matrix[1:3,2:4])

flattened = matrix.flatten()
raveled = matrix.ravel()
print(flattened)
print(raveled)

raveled[0] = 100
print(matrix)
print(raveled)

flattened[0] = 200
print(matrix)
print(flattened)

print(matrix.shape)
print(matrix.ndim)
print(matrix.size)
print(matrix.dtype)

#4
X = np.array([[6, 70, 3], [5, 50, 6], [8, 80, 2], [4, 30, 8]])
y = np.array([40, 65, 30, 85])

print(X.shape)
print(X.ndim)

print(X.T)
print("Transpose changes rows into columns, so each feature becomes a row")

xtx = X.T @ X
print(xtx)

xtx_inv = np.linalg.inv(xtx)
print(xtx_inv)

coefficients = xtx_inv @ X.T @ y
print(coefficients)
print("The coefficients show the effect of sleep hours, activity level, and stress level on assistance score")

new_user = np.array([5, 40, 7])
predicted_score = new_user @ coefficients
print(predicted_score)
