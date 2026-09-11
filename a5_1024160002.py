import numpy as np

#1
arr = np.array([1,2,3,4,5])
print(arr + 2)
print(arr * 3)
print(arr / 2)

#2
arr = np.array([1, 2, 3, 6, 4, 5])
print(arr[::-1])

x = np.array([1,2,3,4,5,1,2,1,1,1])
values, counts = np.unique(x, return_counts=True)
most_frequent = values[np.argmax(counts)]
print(most_frequent)
print(np.where(x == most_frequent))

y = np.array([1, 1, 1, 2, 3, 4, 2, 4, 3, 3])
values, counts = np.unique(y, return_counts=True)
most_frequent = values[np.argmax(counts)]
print(most_frequent)
print(np.where(y == most_frequent))

#3
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print(arr[0,1])
print(arr[2,0])

#4
student = np.linspace(10, 100, 25)
print(student.ndim)
print(student.shape)
print(student.size)
print(student.dtype)
print(student.nbytes)

transpose_student = student.reshape(25,1)
print(transpose_student)
print(student.T)
print("T attribute does not change a 1-D array")

#5
ucs420_student = np.array([[10, 20, 30, 40], [50, 60, 70, 80], [90, 15, 20, 35]])
print(np.mean(ucs420_student))
print(np.median(ucs420_student))
print(np.max(ucs420_student))
print(np.min(ucs420_student))
print(np.unique(ucs420_student))

reshaped_ucs420_student = ucs420_student.reshape(4,3)
print(reshaped_ucs420_student)

resized_ucs420_student = np.resize(ucs420_student, (2,3))
print(resized_ucs420_student)
