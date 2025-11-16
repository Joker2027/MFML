def print_matrix(matrix):
    for row in matrix:
        print("[", end=" ")
        for val in row:
            print(f"{val:8.4f}", end=" ")
        print("]")

def gaussian_elimination(augmented_matrix):
    matrix = [row[:] for row in augmented_matrix]
    matrix = [[float(val) for val in row] for row in matrix]
    rows = len(matrix)
    cols = len(matrix[0])
    
    print("Original Matrix:")
    print_matrix(matrix)
    print("\n" + "="*50 + "\n")
    
    for pivot_row in range(min(rows, cols - 1)):
        max_row = pivot_row
        for k in range(pivot_row + 1, rows):
            if abs(matrix[k][pivot_row]) > abs(matrix[max_row][pivot_row]):
                max_row = k
        
        if max_row != pivot_row:
            matrix[pivot_row], matrix[max_row] = matrix[max_row], matrix[pivot_row]
            print(f"Swapping R{pivot_row + 1} with R{max_row + 1}")
            print_matrix(matrix)
            print()
        
        if abs(matrix[pivot_row][pivot_row]) < 1e-10:
            continue
        
        for row in range(pivot_row + 1, rows):
            if matrix[row][pivot_row] != 0:
                factor = matrix[row][pivot_row] / matrix[pivot_row][pivot_row]
                for col in range(cols):
                    matrix[row][col] = matrix[row][col] - factor * matrix[pivot_row][col]
                print(f"R{row + 1} = R{row + 1} - ({factor:.4f}) * R{pivot_row + 1}")
                print_matrix(matrix)
                print()
    
    return matrix


def main():
    print("="*50)
    print("Example 1")
    print("="*50)
    matrix1 = [
        [2, 1, -1, 8],
        [-3, -1, 2, -11],
        [-2, 1, 2, -3]
    ]
    
    result1 = gaussian_elimination(matrix1)
    print("="*50)
    print("Row Echelon Form:")
    print_matrix(result1)
    print("\n\n")
    
    print("="*50)
    print("Example 2")
    print("="*50)
    matrix2 = [
        [1, 2, 3, 14],
        [2, 5, 2, 18],
        [3, 1, 5, 20]
    ]
    
    result2 = gaussian_elimination(matrix2)
    print("="*50)
    print("Row Echelon Form:")
    print_matrix(result2)
    print("\n\n")
    
    print("="*50)
    print("Enter your own matrix")
    print("="*50)
    
    try:
        rows = int(input("Number of rows: "))
        cols = int(input("Number of columns: "))
        
        print(f"\nEnter matrix ({rows}x{cols}):")
        matrix = []
        for i in range(rows):
            row = list(map(float, input(f"Row {i + 1}: ").split()))
            if len(row) != cols:
                print("Wrong number of columns!")
                return
            matrix.append(row)
        
        print("\n")
        result = gaussian_elimination(matrix)
        print("="*50)
        print("Row Echelon Form:")
        print_matrix(result)
        
    except:
        print("\nSomething went wrong. Check your input.")


if __name__ == "__main__":
    main()
