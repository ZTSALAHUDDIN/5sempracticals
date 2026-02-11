import numpy as np
import time

def step(z):
    return 1 if z >= 0 else 0

def train_perceptron(X, Y, epochs=5, lr=0.1):
    weights = np.zeros(X.shape[1])
    bias = 0
    nodes_explored = 0

    start_time = time.time()
    for epoch in range(epochs):
        for i in range(len(X)):
            z = np.dot(X[i], weights) + bias
            y_pred = step(z)
            nodes_explored += 1
            error = Y[i] - y_pred
            weights += lr * error * X[i]
            bias += lr * error
    end_time = time.time()
    
    execution_time = (end_time - start_time) * 1000  # ms
    V = X.shape[0]
    E = np.count_nonzero(X)
    
    return weights, bias, nodes_explored, execution_time, V, E

def test_perceptron(X, weights, bias):
    for i in range(len(X)):
        y_pred = step(np.dot(X[i], weights) + bias)
        print(f"Input: {X[i]} -> Output: {y_pred}")

# ---------------------------
# Example 1: Spam Detection
# ---------------------------
X_spam = np.array([[0,0], [1,0], [0,1], [1,1]])
Y_spam = np.array([0, 1, 1, 1])

print("Spam Detection Training and Testing:")
weights, bias, nodes, exec_time, V, E = train_perceptron(X_spam, Y_spam)
test_perceptron(X_spam, weights, bias)
print(f"Nodes Explored: {nodes}, Execution Time: {exec_time:.4f} ms")
print(f"Time Complexity: O(E log V) ≈ O({E} log {V})")
print(f"Space Complexity: O(V + E) ≈ O({V + E})\n")

# ---------------------------
# Example 2: AND Gate
# ---------------------------
X_and = np.array([[0,0], [0,1], [1,0], [1,1]])
Y_and = np.array([0, 0, 0, 1])

print("AND Gate Training and Testing:")
weights, bias, nodes, exec_time, V, E = train_perceptron(X_and, Y_and)
test_perceptron(X_and, weights, bias)
print(f"Nodes Explored: {nodes}, Execution Time: {exec_time:.4f} ms")
print(f"Time Complexity: O(E log V) ≈ O({E} log {V})")
print(f"Space Complexity: O(V + E) ≈ O({V + E})\n")

# ---------------------------
# Example 3: XOR Gate
# ---------------------------
X_xor = np.array([[0,0], [0,1], [1,0], [1,1]])
Y_xor = np.array([0, 1, 1, 0])

print("XOR Gate Training and Testing (Perceptron Limitation):")
weights, bias, nodes, exec_time, V, E = train_perceptron(X_xor, Y_xor, epochs=10)
test_perceptron(X_xor, weights, bias)
print(f"Nodes Explored: {nodes}, Execution Time: {exec_time:.4f} ms")
print(f"Time Complexity: O(E log V) ≈ O({E} log {V})")
print(f"Space Complexity: O(V + E) ≈ O({V + E})")