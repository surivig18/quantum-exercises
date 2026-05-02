"""
Week 1 — Linear algebra: vectors & matrices
Phase 0: Math Refresh

Resource: 3Blue1Brown 'Essence of Linear Algebra' ch. 1–5
Key idea: every quantum gate is a matrix acting on a qubit vector.
"""

import numpy as np


# ---------------------------------------------------------------------------
# Core concepts
# ---------------------------------------------------------------------------

def vector_basics():
    """Vectors as column arrays — the state of a qubit will be one of these."""
    v = np.array([1, 0])       # |0> basis vector
    w = np.array([0, 1])       # |1> basis vector

    print("v =", v)
    print("w =", w)
    print("v + w =", v + w)
    print("2v =", 2 * v)
    print("dot product v·w =", np.dot(v, w))   # orthogonal → 0


def matrix_as_transformation():
    """Matrix multiplication as applying a linear transformation."""
    # Pauli-X gate (NOT gate): flips |0> <-> |1>
    X = np.array([[0, 1],
                  [1, 0]])

    ket0 = np.array([1, 0])   # |0>
    ket1 = np.array([0, 1])   # |1>

    print("X|0> =", X @ ket0, "  (should be |1>)")
    print("X|1> =", X @ ket1, "  (should be |0>)")


def matrix_composition():
    """Applying two gates in sequence = multiplying their matrices."""
    X = np.array([[0, 1], [1, 0]])
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)

    # H then X
    HX = H @ X   # note: rightmost matrix is applied first
    ket0 = np.array([1, 0])
    print("(H then X)|0> via composition:", HX @ ket0)
    print("Step by step:  X|0> =", X @ ket0, "  H(X|0>) =", H @ (X @ ket0))


# ---------------------------------------------------------------------------
# Exercises — fill in the '???' and run to check
# ---------------------------------------------------------------------------

def exercise_1():
    """Find the result of applying the identity matrix to |1>."""
    I = np.eye(2)
    ket1 = np.array([0, 1])
    result = I @ ket1
    expected = np.array([0, 1])
    assert np.allclose(result, expected), f"Got {result}"
    print("Exercise 1 passed: I|1> =", result)


def exercise_2():
    """Verify that applying X twice returns you to the start (X² = I)."""
    X = np.array([[0, 1], [1, 0]])
    X_squared = X @ X
    assert np.allclose(X_squared, np.eye(2)), f"Got {X_squared}"
    print("Exercise 2 passed: X² = I")


def exercise_3():
    """The Hadamard gate H applied twice is the identity. Verify."""
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    H_squared = H @ H
    assert np.allclose(H_squared, np.eye(2)), f"Got {H_squared}"
    print("Exercise 3 passed: H² = I")


if __name__ == "__main__":
    print("=== Vector basics ===")
    vector_basics()
    print("\n=== Matrix as transformation ===")
    matrix_as_transformation()
    print("\n=== Matrix composition ===")
    matrix_composition()
    print("\n=== Exercises ===")
    exercise_1()
    exercise_2()
    exercise_3()
