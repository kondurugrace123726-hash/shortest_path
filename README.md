# shortest_path
# 🚀 Shortest Path with K Free Edges

## 📌 Problem Statement
In a graph of N cities and M bidirectional roads (with travel time), there are K magical bridges that allow zero-cost travel between specific cities.

Each magical bridge can be used **at most once**, and you can use **at most K bridges total**.

Find the **minimum time** required to travel from city `1` to city `N`.

---

## 🧠 Approach
**modified Dijkstra’s Algorithm** with an additional state:

(node, bridges_used)

- Normal roads → add cost
- Magical bridges → cost = 0 (if bridges remaining)

We maintain a 2D distance array:

---

## ⚙️ Algorithm
1. Use adjacency list for graph
2. Use priority queue (min-heap)
3. Explore:
   - Normal edges
   - Magical edges (if bridges left)
4. Return minimum of all `dist[N][0...K]`

---

## ⏱️ Complexity
- Time: O((N + M + K) log (N * K))
- Space: O(N * K)

---

## 🧪 Edge Cases
- No path exists → return `-1`
- K = 0 → normal shortest path
- Direct magical bridge → result may be `0`

---
