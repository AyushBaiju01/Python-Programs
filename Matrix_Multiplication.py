def multiply_matrices(matrix1, matrix2):
    row1 = len(matrix1)
    col1 = len(matrix1[0])
    row2 = len(matrix2)
    col2 = len(matrix2[0])

    if col1 != row2:
        return("Matrix Multiplication is not possible")
    
    result = [[0 for _ in range(col2)] for _ in range(row1)]

    for i in range(row1):
        for j in range(col2):
            for k in range(col1):
                result[i][j] += matrix1[i][k]*matrix2[k][j]

    return result

matrix1 = []
matrix2 = []

print("Enter the dimensions of Matrix1:")
a1 = int(input("Enter the Row Length:"))
b1 = int(input("Enter the Column Length:"))

print("Enter the elements of Matrix1:")
for i in range(a1):
    row = []
    for j in range(b1):
        m = int(input(":"))
        row.append(m)
    matrix1.append(row)

print("Enter the dimensions of Matrix2:")
a2 = int(input("Enter the Row Length:"))
b2 = int(input("Enter the Column Length:"))

print("Enter the elements of Matrix2:")
for i in range(a2):
    row = []
    for j in range(b2):
        m = int(input(":"))
        row.append(m)
    matrix2.append(row)

result_matrix = multiply_matrices(matrix1, matrix2)

if isinstance(result_matrix, str):
    print(result_matrix)

else:
    for row in result_matrix:
        print(row)