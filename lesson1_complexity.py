import time
import numpy as np

# Let's explore Time and Space Complexity in Python with ML examples

# 1. O(1) - Constant Time
# Looking up an embedding vector by token ID.
def get_token_embedding(embedding_matrix, token_id):
    """
    Given a matrix of shape (vocab_size, embedding_dim) and a token_id,
    returns the embedding vector.
    Time Complexity: O(1) - array indexing takes constant time.
    Space Complexity: O(1) - returns a reference, no new memory is allocated.
    """
    return embedding_matrix[token_id]


# 2. O(N) - Linear Time
# Computing element-wise ReLU activation on a vector of size N.
def relu_activation(vector):
    """
    Computes ReLU(x) = max(0, x) for every element in the vector.
    Time Complexity: O(N) - we visit each of the N elements exactly once.
    Space Complexity: O(N) - we create a new vector of the same size to store output.
    """
    output = []
    for val in vector:
        if val > 0:
            output.append(val)
        else:
            output.append(0.0)
    return output


# 3. O(N^2) - Quadratic Time
# Naive calculation of dot products for self-attention.
def naive_attention_weights(queries, keys):
    """
    For N query vectors and N key vectors of dimension D, compute the raw attention weights.
    Here we assume queries and keys are lists of length N, each containing a list of dimension D.
    Time Complexity: O(N^2 * D) -> If D is a constant, this scales quadratically with sequence length N: O(N^2).
    Space Complexity: O(N^2) -> To store the N x N attention score matrix.
    """
    N = len(queries)
    D = len(queries[0])
    attention_matrix = [[0.0 for _ in range(N)] for _ in range(N)]
    
    for i in range(N): # O(N)
        for j in range(N): # O(N)
            # Dot product of queries[i] and keys[j] of size D -> O(D)
            dot_product = sum(queries[i][k] * keys[j][k] for k in range(D))
            attention_matrix[i][j] = dot_product
            
    return attention_matrix


# ==========================================
# EXERCISE: Analyze the complexity of the functions below.
# Write down your answers or discuss them with me.
# ==========================================

# Exercise 1: Naive O(N^3) Matrix Multiplication
def naive_matrix_multiply(A, B):
    """
    Multiplies two NxN matrices A and B.
    What is the Time and Space Complexity?
    """
    N = len(A)
    # Initialize output matrix with zeros
    C = [[0.0 for _ in range(N)] for _ in range(N)]
    
    for i in range(N):
        for j in range(N):
            for k in range(N):
                C[i][j] += A[i][k] * B[k][j]
    return C


# Exercise 2: Binary Search for Hyperparameter Tuning
# Imagine search_space is a sorted list of learning rates.
def search_learning_rate(sorted_lrs, target_lr):
    """
    Searches for a specific target learning rate in a sorted list.
    What is the Time and Space Complexity?
    """
    low = 0
    high = len(sorted_lrs) - 1
    
    while low <= high:
        mid = (low + high) // 2
        if sorted_lrs[mid] == target_lr:
            return mid
        elif sorted_lrs[mid] < target_lr:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1


if __name__ == "__main__":
    # Test Relu O(N) scaling
    for size in [1000, 5000, 10000]:
        vector = list(np.random.randn(size))
        start = time.perf_counter()
        _ = relu_activation(vector)
        end = time.perf_counter()
        print(f"ReLU on size {size:5d}: {(end - start) * 1000:.3f} ms")
