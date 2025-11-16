import math

def print_matrix(matrix):
    for row in matrix:
        print("[", end=" ")
        for val in row:
            print(f"{val:8.4f}", end=" ")
        print("]")

def print_vector(vec, name):
    print(f"{name} = [", end=" ")
    for val in vec:
        print(f"{val:8.4f}", end=" ")
    print("]")

def dot_product(v1, v2):
    return sum(v1[i] * v2[i] for i in range(len(v1)))

def vector_norm(v):
    return math.sqrt(dot_product(v, v))

def normalize(v):
    norm = vector_norm(v)
    return [x / norm for x in v]

def gram_schmidt(A):
    rows = len(A)
    cols = len(A[0])
    
    print("Input Matrix A:")
    print_matrix(A)
    print("\nColumn vectors:")
    
    vectors = []
    for j in range(cols):
        col = [A[i][j] for i in range(rows)]
        vectors.append(col)
        print_vector(col, f"a{j+1}")
    
    print("\n" + "="*50)
    print("Starting Gram-Schmidt Process...\n")
    
    u_vectors = []
    q_vectors = []
    
    for i in range(cols):
        print(f"Step {i+1}:")
        
        u = vectors[i][:]
        print(f"Starting with a{i+1}")
        
        for j in range(i):
            proj_scalar = dot_product(vectors[i], q_vectors[j])
            print(f"Projection of a{i+1} onto q{j+1} = {proj_scalar:.4f}")
            
            for k in range(rows):
                u[k] = u[k] - proj_scalar * q_vectors[j][k]
        
        u_vectors.append(u)
        print_vector(u, f"u{i+1}")
        
        norm = vector_norm(u)
        print(f"||u{i+1}|| = {norm:.4f}")
        
        q = normalize(u)
        q_vectors.append(q)
        print_vector(q, f"q{i+1}")
        print()
    
    Q = [[q_vectors[j][i] for j in range(cols)] for i in range(rows)]
    
    return Q

def verify_orthonormal(Q):
    cols = len(Q[0])
    rows = len(Q)
    
    q_vecs = [[Q[i][j] for i in range(rows)] for j in range(cols)]
    
    print("\nChecking orthonormality:")
    print("-" * 50)
    
    all_good = True
    
    for i in range(cols):
        norm = vector_norm(q_vecs[i])
        print(f"||q{i+1}|| = {norm:.4f}", end="")
        if abs(norm - 1.0) < 1e-6:
            print(" (OK)")
        else:
            print(" (Not normalized)")
            all_good = False
    
    print("\nDot products (should be 0 for different vectors):")
    for i in range(cols):
        for j in range(i+1, cols):
            dot = dot_product(q_vecs[i], q_vecs[j])
            print(f"q{i+1} · q{j+1} = {dot:.6f}", end="")
            if abs(dot) < 1e-6:
                print(" (OK)")
            else:
                print(" (Not orthogonal)")
                all_good = False
    
    if all_good:
        print("\nAll vectors are orthonormal!")
    else:
        print("\nVectors are not perfectly orthonormal")

def main():
    print("="*50)
    print("Gram-Schmidt Orthogonalization")
    print("="*50)
    
    try:
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))
        
        print(f"\nEnter the {rows}x{cols} matrix (row by row):")
        A = []
        for i in range(rows):
            row = list(map(float, input(f"Row {i + 1}: ").split()))
            if len(row) != cols:
                print("Wrong number of elements!")
                return
            A.append(row)
        
        print("\n" + "="*50 + "\n")
        
        Q = gram_schmidt(A)
        
        print("="*50)
        print("Orthonormal Matrix Q:")
        print_matrix(Q)
        print("="*50)
        
        try:
            verify = input("\nVerify orthonormality? (y/n): ").lower()
            if verify == 'y':
                verify_orthonormal(Q)
        except:
            pass
    
    except ValueError:
        print("Invalid input! Enter numbers only.")
    except:
        print("Something went wrong!")

if __name__ == "__main__":
    main()
