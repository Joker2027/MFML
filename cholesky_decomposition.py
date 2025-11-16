import math

def print_matrix(matrix):
    for row in matrix:
        print("[", end=" ")
        for val in row:
            print(f"{val:8.4f}", end=" ")
        print("]")

def cholesky_decomposition(A):
    n = len(A)
    L = [[0.0] * n for _ in range(n)]
    
    print("Input Matrix A:")
    print_matrix(A)
    print("\nStarting Cholesky Decomposition...\n")
    
    for i in range(n):
        for j in range(i + 1):
            if i == j:
                sum_val = sum(L[i][k] ** 2 for k in range(j))
                val = A[i][i] - sum_val
                if val <= 0:
                    print(f"Error: Matrix is not positive definite!")
                    return None
                L[i][j] = math.sqrt(val)
                print(f"L[{i}][{j}] = sqrt({A[i][i]:.4f} - {sum_val:.4f}) = {L[i][j]:.4f}")
            else:
                sum_val = sum(L[i][k] * L[j][k] for k in range(j))
                L[i][j] = (A[i][j] - sum_val) / L[j][j]
                print(f"L[{i}][{j}] = ({A[i][j]:.4f} - {sum_val:.4f}) / {L[j][j]:.4f} = {L[i][j]:.4f}")
    
    return L

def verify_decomposition(A, L):
    n = len(A)
    LT = [[L[j][i] for j in range(n)] for i in range(n)]
    
    result = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += L[i][k] * LT[k][j]
    
    print("\nVerification: L * L^T =")
    print_matrix(result)
    
    match = True
    for i in range(n):
        for j in range(n):
            if abs(result[i][j] - A[i][j]) > 1e-6:
                match = False
                break
    
    if match:
        print("\nVerification successful! L * L^T = A")
    else:
        print("\nVerification failed!")

def main():
    print("="*50)
    print("Cholesky Decomposition")
    print("="*50)
    print("Note: Matrix must be symmetric and positive definite\n")
    
    try:
        n = int(input("Enter matrix size (n x n): "))
        
        print(f"\nEnter the {n}x{n} matrix (row by row):")
        A = []
        for i in range(n):
            row = list(map(float, input(f"Row {i + 1}: ").split()))
            if len(row) != n:
                print("Wrong number of elements!")
                return
            A.append(row)
        
        print("\n" + "="*50 + "\n")
        
        L = cholesky_decomposition(A)
        
        if L:
            print("\n" + "="*50)
            print("Lower Triangular Matrix L:")
            print_matrix(L)
            print("="*50)
            
            try:
                verify = input("\nVerify the result? (y/n): ").lower()
                if verify == 'y':
                    verify_decomposition(A, L)
            except:
                pass
    
    except ValueError:
        print("Invalid input! Enter numbers only.")
    except:
        print("Something went wrong!")

if __name__ == "__main__":
    main()
