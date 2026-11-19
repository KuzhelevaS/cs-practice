import numpy as np

hours = np.array([i for i in range(0, 22, 3)])
print(hours, hours.shape, hours.ndim, hours.size, hours.dtype)

line = np.array([i/4 for i in range(0, 5)])
print(line, line.shape, line.ndim, line.size, line.dtype)

zeros = np.array([0 for _ in range(6)])
print(zeros, zeros.shape, zeros.ndim, zeros.size, zeros.dtype)

unknown_table = np.array([[-1, -1, -1], [-1, -1, -1]])
print(unknown_table, unknown_table.shape, unknown_table.ndim, unknown_table.size, unknown_table.dtype)

identity = np.array([[1, 0, 0],[0, 1, 0],[0, 0, 1]])
print(identity, identity.shape, identity.ndim, identity.size, identity.dtype)


# task 2

print(hours[2])
print(hours[hours.size - 1])
print(hours[2:6])
print([el for i, el in enumerate(hours) if i % 2 == 1])
print([el for el in sorted(hours, reverse=True)])


# task 4

matrix = np.arange(1, 26).reshape(5, 5)
