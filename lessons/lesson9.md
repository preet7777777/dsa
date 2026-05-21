# Lesson 9: Hashing & Hash Tables

A **Hash Table** (or Hash Map) is a data structure that maps keys to values, providing extremely fast operations ($O(1)$ on average). In Python, dictionaries (`dict`) and sets (`set`) are implemented as hash tables.

---

## 1. How a Hash Table Works

1.  **Hash Function**: Takes a key (e.g., `"apple"`) and computes an integer code.
2.  **Modulo Operation**: Maps the hash code to a valid array index: `index = hash(key) % array_size`.
3.  **Storage**: Stores the key-value pair at that index in an underlying array.

```
Key: "apple" ---> [ Hash Function ] ---> Hash Code: 8329 ---> Index = 8329 % 10 = 9
Underlying Array:
[ 0: None, 1: None, ... 9: ("apple", $1.50) ]
```

---

## 2. Hash Collisions

A **collision** occurs when two different keys map to the same array index (e.g., `hash("apple") % 10 == hash("orange") % 10`).

### Collision Handling Strategies
1.  **Chaining (Open Hashing)**: Each slot in the array contains a linked list. If a collision occurs, we append the key-value pair to the linked list in that slot.
2.  **Open Addressing (Closed Hashing)**:
    *   **Linear Probing**: If a slot is occupied, search the next slot sequentially (`index + 1`, `index + 2`...) until an empty slot is found.
    *   **Quadratic Probing**: Search slots quadratically: `index + 1^2`, `index + 2^2`, `index + 3^2`...

### Load Factor & Resizing
The **load factor** $\lambda = \frac{N}{M}$ (where $N$ is elements stored, $M$ is table capacity).
*   If the load factor exceeds a threshold (typically $0.7$), the hash table automatically resizes (doubles in size) and **rehashes** all elements to prevent performance degradation.

---

## 3. ML Connection: Feature Hashing & LSH

1.  **The Hashing Trick**: In recommendation systems (e.g., predicting ad clicks), categorical features (like user ID or query terms) can have millions of unique values. Creating a one-hot encoding vector of size 10 million is memory-prohibitive. Instead, we use **Feature Hashing**: apply a hash function to map categorical strings directly to a fixed index range $[0, D-1]$ (e.g., $D=10,000$). This maps any input to a dense, fixed-size vector.
2.  **Locality Sensitive Hashing (LSH)**: Standard hashing maps different items to different slots. LSH is a special hashing technique that maps **similar vectors** (close in distance) to the **same slots** with high probability. This is the foundation of Approximate Nearest Neighbor (ANN) search used in vector databases (like Faiss or Milvus) to retrieve similar embeddings rapidly.

---

## 📝 Practice Exercises

Open `lesson9_hashing.py` to write your solutions:
1.  **Character Count**: Count occurrences of each character using a dictionary.
2.  **First Non-Repeating Character**: Find the first character in a string that does not repeat. If all repeat, return `None`.
3.  **Two-Sum Problem**: Given an array of integers `nums` and a `target`, return the indexes of the two numbers that add up to `target`. Solve this in $O(N)$ time using hashing.
