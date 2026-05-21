# Google ML System Design (MLSD) Guide

ML System Design rounds evaluate your ability to design end-to-end machine learning pipelines that are scalable, reliable, and run efficiently under low latency constraints.

---

## 🏗️ The 6-Step MLSD Design Framework

When asked to design an ML system (e.g., "Design YouTube Recommendations" or "Design Google Play Search Autocomplete"), use this framework:

```
1. Clarify & Formulate ──> 2. Data & Features ──> 3. Model Architecture
         │                         │                       │
         ▼                         ▼                       ▼
6. Monitor & Maintain <── 5. Serving & Inference <── 4. Training & Scaling
```

---

### 1. Clarification & Problem Formulation (5-7 mins)
*   **Business Goal**: What are we optimizing for? (e.g., user watch time, ad click-through rate, app downloads).
*   **System Constraints**: 
    *   *Latency Budget*: Does inference need to be < 50ms? (Critical for recommendation/ranking).
    *   *Throughput*: How many queries per second (QPS) must the system handle?
    *   *Resources*: Do we serve on edge devices (mobile) or server clusters (GPUs/TPUs)?
*   **ML Task Formulation**: Map the business goal to an ML task:
    *   Binary Classification (Click vs No-Click).
    *   Multi-stage Ranking (Candidate Generation $\to$ Heavy Ranking).
    *   Sequence Generation (Autoregressive text prediction).
*   **Metrics**: 
    *   *Offline*: ROC-AUC, F1-Score, NDCG (ranking), Mean Absolute Error.
    *   *Online*: Click-Through Rate (CTR), Conversion Rate (CVR), Revenue, Latency.

---

### 2. Data Pipeline & Feature Engineering (8-10 mins)
*   **Data Ingestion & Splits**: Train, validation, and test splits. Discuss time-based splits to avoid leakage of future data (covariate shift).
*   **Feature Taxonomy**:
    *   *User Features*: Age, location, historical click history, embeddings.
    *   *Item Features*: Category, tags, popularity metrics, image/text embeddings.
    *   *Context Features*: Time of day, device type, network connection speed.
*   **Feature Preprocessing**:
    *   *Continuous features*: Log-transform, bucketization, min-max normalization.
    *   *Categorical features*: One-hot encoding (for low-cardinality), **Feature Hashing** (the hashing trick for high-cardinality sparse categories like user IDs).
*   **Label Engineering**: How do we define positive/negative labels? (e.g., clicked and watched > 30s is a positive label; clicked but bounced in 2s is a negative label).

---

### 3. Model Architecture (8-10 mins)
*   **Baseline Model**: Start simple (e.g., Logistic Regression or light XGBoost) to establish a speed/accuracy baseline.
*   **Deep Learning Models**: Transition to deep networks:
    *   *Two-Tower Neural Networks*: Left tower processes User features; Right tower processes Item features. Output is the cosine similarity of their embedding vectors. (Excellent for fast candidate generation).
    *   *Wide & Deep Learning*: Wide part handles memorization of sparse features; Deep part handles generalization of dense representations.
*   **Encoder/Sequence Models**: Transformers or RNNs for sequential user interaction logs.

---

### 4. Training & Scaling (5-7 mins)
*   **Loss Functions**: Binary Cross-Entropy (for classification), Triplet Loss (for embedding learning), Contrastive Loss.
*   **Optimization**: Adam, SGD with learning rate decay, warm-up schedules.
*   **Scaling Strategy**:
    *   *Data Parallelism*: Replicate the model across multiple GPUs; split the mini-batch among them.
    *   *Model/Parameter Parallelism*: Split model layers or massive embedding tables across different GPUs (required for LLMs/massive recommendation systems).
    *   *Parameter Server Pattern*: Workers fetch weights from parameter servers, compute gradients on a slice of data, and push gradients back.

---

### 5. Serving & Inference (5-7 mins)
*   **Retrieval (Candidate Generation)**:
    *   Instead of scoring 10 million items for a user (which is $O(N)$), retrieve the top 100 items using **Approximate Nearest Neighbors (ANN)** search on two-tower embeddings.
    *   Use **Locality Sensitive Hashing (LSH)** or **Hierarchical Navigable Small World (HNSW)** graphs ($O(\log N)$ search time).
*   **Ranking**:
    *   Run a heavy neural network or GBDT over the 100 candidates to predict precise probabilities.
*   **Model Compression for Low Latency**:
    *   *Quantization*: Convert float32 weights to int8 (reduces size by 4x, speeds up execution).
    *   *Knowledge Distillation*: Train a smaller student model to mimic a large teacher model.
    *   *Pruning*: Zero out unimportant weights.

---

### 6. Monitoring & Maintenance (3-5 mins)
*   **Data Drift**: Input feature distributions changing over time (e.g., seasonal changes).
*   **Concept Drift**: The relationship between features and target labels changing (e.g., user preferences shift).
*   **Feedback Loops**: The system's own recommendations influence user behavior, biasing future training data. Correct this using exploration strategies (e.g., Multi-Armed Bandits).
