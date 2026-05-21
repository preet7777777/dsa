# Lesson 8: Recursion

Recursion is a programming technique where a function calls itself, directly or indirectly, to solve smaller instances of the same problem.

---

## 1. Anatomy of a Recursive Function

Every valid recursive function must have two components:
1.  **Base Case**: The termination condition that stops the recursion. Without it, you will get an infinite loop resulting in a **Stack Overflow** error.
2.  **Recursive Step**: The part where the function calls itself with a smaller input, moving closer to the base case.

```
Example: Computing Factorial of 3 (3!)
fact(3) -> 3 * fact(2)
                 fact(2) -> 2 * fact(1)
                                  fact(1) -> 1 (Base case reached)
Accumulating results back:
fact(3) = 3 * (2 * 1) = 6
```

---

## 2. Recursion vs. Iteration

| Feature | Recursion | Iteration (Loops) |
| :--- | :--- | :--- |
| **State Storage** | Uses system **call stack** memory. | Uses local loop variables. |
| **Memory Overhead**| High (each recursive call allocates a new stack frame). | Low (uses constant stack space $O(1)$). |
| **Code Simplicity** | Very clean and elegant for hierarchical data (trees, graphs). | Can be longer and more complex for trees/graphs. |

---

## 3. ML Connection: Backpropagation & Decision Trees

1.  **Backpropagation**: A neural network is represented as a directed graph of operations. To compute gradients, we recursively apply the chain rule of calculus starting from the loss node backward. 
2.  **Decision Trees**: Algorithms like CART (Classification and Regression Trees) split data recursively. The function `build_tree(data)` finds the best feature split, splits the data into `left_subset` and `right_subset`, and recursively calls `build_tree(left_subset)` and `build_tree(right_subset)` until a stopping criterion (base case) is met.

---

## 📝 Practice Exercises

Open `lesson8_recursion.py` to write your solutions:
1.  **Print N to 1**: Print numbers from $N$ down to 1 recursively.
2.  **Fibonacci Number**: Compute the $N$-th Fibonacci number recursively (analyze why naive recursion is $O(2^N)$ time and how we can optimize it).
3.  **Count Digits**: Recursively count the number of digits in a positive integer.
4.  **Power Function**: Implement `power(base, exp)` to compute $base^{exp}$ recursively. Optimize it to run in $O(\log \text{exp})$ time.
