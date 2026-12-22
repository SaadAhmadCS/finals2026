# 09 — Graph Algorithms

Lectures 22–23 · Syllabus weeks 27–30 · Exam: Fall 2024 final Q6 **BFS (10 marks)**; graphs are the main post-mid topic not yet seen in a recent Q1–Q7 slot, so expect at least theory or a traversal.

## 1. Terminology (Lecture 22)
- G = (V, E). **Adjacent** vertices share an edge. **Degree** = number of edges at a vertex (directed: **in-degree**, **out-degree**). Isolated vertex: degree 0.
- **Path:** sequence of vertices joined by edges; **simple path:** no repeated vertex; **closed path:** starts = ends; **cycle:** closed simple path of length ≥ 3.
- **Connected** (undirected): a path between every pair. **Strongly connected** (directed): u→v and v→u paths for every pair. **Unilaterally connected:** for every pair, a path in at least one direction.
- **Complete graph** Kₙ: every pair adjacent, n(n−1)/2 edges. **Tree:** connected, acyclic, n−1 edges.
- **Weighted/labeled** graph: edges carry values. **Multigraph:** parallel edges and/or loops. **Source:** in-degree 0, out-degree > 0. **Sink:** out-degree 0, in-degree > 0.
- **DAG:** directed acyclic graph.

## 2. Representations
| | Adjacency matrix | Adjacency list |
|---|---|---|
| Space | Θ(V²) | Θ(V + E) |
| Is (u,v) an edge? | Θ(1) | O(deg u) |
| List neighbours of u | Θ(V) | Θ(deg u) |
| Best for | dense graphs, Floyd/Warshall | sparse graphs, BFS/DFS |
Undirected ⇒ matrix is symmetric. Weighted ⇒ store weights (∞ for no edge).

Applications: maps/GPS (shortest paths), social networks (friend suggestions), web graph (PageRank), OS resource-allocation graph (cycle ⇒ deadlock), networks (max flow), scheduling (topological sort).

---

## 3. Breadth-First Search (BFS) — queue, level by level
```
BFS(G, s)
  for each u: color[u] = WHITE; d[u] = ∞; π[u] = NIL
  color[s] = GRAY; d[s] = 0; Q = {s}
  while Q not empty
     u = DEQUEUE(Q)
     for each v in Adj[u]                // in the given (usually alphabetical) order
        if color[v] == WHITE
           color[v] = GRAY; d[v] = d[u] + 1; π[v] = u; ENQUEUE(Q, v)
     color[u] = BLACK
```
Time **O(V + E)** (adjacency list), O(V²) with a matrix. Gives **shortest paths (fewest edges)** in unweighted graphs; π builds the BFS tree.

**How to answer "apply BFS and show the visited list" (Fall 2024 Q6):** make a table with columns *Dequeued vertex | Neighbours added | Queue after | Visited list*. Visit neighbours in alphabetical order unless told otherwise.

### Example (Lecture 22 graph): A: B C E · B: A C F · C: A B D · D: E C F · E: A D · F: B D — start A

| Step | Dequeue | Enqueue (unvisited neighbours) | Queue | Visited |
|---|---|---|---|---|
| 0 | – | A | A | A |
| 1 | A | B, C, E | B C E | A B C E |
| 2 | B | F | C E F | A B C E F |
| 3 | C | D | E F D | A B C E F D |
| 4 | E | – | F D | |
| 5 | F | – | D | |
| 6 | D | – | ∅ | |

**BFS order: A, B, C, E, F, D.**

### Example 2: A: B C · B: A D E · C: A F · D: B · E: B F · F: C E G · G: F — start A
BFS order **A, B, C, D, E, F, G**; distances A0, B1, C1, D2, E2, F2, G3. BFS tree edges: A–B, A–C, B–D, B–E, C–F, F–G.

---

## 4. Depth-First Search (DFS) — stack / recursion, go deep first
```
DFS(G)
  for each u: color[u] = WHITE
  time = 0
  for each u in V: if color[u] == WHITE: DFS-VISIT(u)

DFS-VISIT(u)
  time++; d[u] = time; color[u] = GRAY        // discovered
  for each v in Adj[u]
     if color[v] == WHITE: π[v] = u; DFS-VISIT(v)
  color[u] = BLACK; time++; f[u] = time       // finished
```
Time **Θ(V + E)**.
- Lecture 22 graph from A (stack): **A, B, C, D, E, F**.
- Example 2 graph from A: **A, B, D, E, F, C, G**.
- **Edge types** (directed): tree, back (to an ancestor ⇒ **cycle**), forward, cross. A directed graph is acyclic ⇔ DFS finds no back edge.
- **Parenthesis theorem:** intervals [d, f] of two vertices are either nested or disjoint.

| | BFS | DFS |
|---|---|---|
| Data structure | queue (FIFO) | stack (LIFO) / recursion |
| Order | level by level | as deep as possible, then backtrack |
| Shortest path (unweighted) | yes | no |
| Uses | shortest paths, bipartite test, web crawling | topological sort, SCC, cycle detection, mazes |
| Time | O(V+E) | O(V+E) |

---

## 5. Topological sort (DAG only)
Linear order of vertices such that for every edge u→v, u comes before v (e.g., course prerequisites, task scheduling, getting dressed).

**Method 1 (DFS):** run DFS; when a vertex finishes, put it at the **front** of a list ⇒ order by **decreasing finish time**. Θ(V+E).
**Method 2 (Kahn / source removal, Levitin):** repeatedly output a vertex with in-degree 0 and delete it with its outgoing edges.

**Example:** edges 1→2, 1→3, 2→4, 3→4, 3→5, 4→6, 5→6.
- Kahn: in-degrees 1:0 → output 1; then 2, 3 become 0 → output 2, 3; then 4 (after 2 and 3), 5; then 6 ⇒ **1, 2, 3, 4, 5, 6**.
- DFS from 1 (neighbours in order): finish order 6, 4, 2, 5, 3, 1 ⇒ reverse ⇒ **1, 3, 5, 2, 4, 6**. (Both are valid.)

---

## 6. Strongly Connected Components (SCC) — Kosaraju
1. Run DFS on G, record finish times.
2. Build Gᵀ (reverse every edge).
3. Run DFS on Gᵀ, taking vertices in **decreasing finish time** from step 1. Each DFS tree is one SCC.
Time Θ(V + E).

**Example (CLRS):** a→b, b→c, b→e, b→f, c→d, c→g, d→c, d→h, e→a, e→f, f→g, g→f, g→h, h→h.
SCCs: **{a, b, e}, {c, d}, {f, g}, {h}**. The component graph (each SCC shrunk to a node) is always a DAG.

---

## 7. Warshall's algorithm — transitive closure (reachability)
R⁽ᵏ⁾[i][j] = 1 if there is a path i→j using only vertices 1..k as intermediates.
```
R(0) = adjacency matrix
for k = 1..n: for i = 1..n: for j = 1..n:
    R[i][j] = R[i][j] OR (R[i][k] AND R[k][j])
```
Time **Θ(n³)**. Rule for hand-working: in R⁽ᵏ⁾, a 0 at (i, j) becomes 1 iff row i has a 1 in column k **and** column j has a 1 in row k.

**Example (Levitin):** a→b, b→d, d→a, d→c (order a, b, c, d)
```
R(0)        R(1) (via a)   R(2) (via b)   R(3) (via c)   R(4) (via d)
0 1 0 0     0 1 0 0        0 1 0 1        0 1 0 1        1 1 1 1
0 0 0 1     0 0 0 1        0 0 0 1        0 0 0 1        1 1 1 1
0 0 0 0     0 0 0 0        0 0 0 0        0 0 0 0        0 0 0 0
1 0 1 0     1 1 1 0        1 1 1 1        1 1 1 1        1 1 1 1
```
**"Your turn" from the lecture** (1→2, 2→3, 3→4): closure has 1→2,3,4; 2→3,4; 3→4.

---

## 8. Floyd's algorithm — all-pairs shortest paths
D⁽ᵏ⁾[i][j] = shortest path i→j with intermediates from {1..k}.
```
D(0) = weight matrix (0 on diagonal, ∞ where no edge)
for k = 1..n: for i = 1..n: for j = 1..n:
    D[i][j] = min( D[i][j], D[i][k] + D[k][j] )
```
Time **Θ(n³)**, space Θ(n²). Works with negative edges but **no negative cycles**. It is DP (optimal substructure on the set of allowed intermediates). Hand rule: for each k, only cells where row i's k-th entry and column j's k-th entry are both finite can improve; row k and column k never change in step k.

**Example (Lecture 23, example 2)**
```
D(0)                 D(1) via A           D(2) via B           D(3) via C           D(4) via D = D(5)
   A B C D E            A B C D E            A B C D E            A B C D E            A B C D E
A  0 4 ∞ 5 ∞         A  0 4 ∞ 5 ∞         A  0 4 5 5 10        A  0 4 5 5 10        A  0 4 5 5 7
B  ∞ 0 1 ∞ 6         B  ∞ 0 1 ∞ 6         B  ∞ 0 1 ∞ 6         B  3 0 1 4 6         B  3 0 1 4 6
C  2 ∞ 0 3 ∞         C  2 6 0 3 ∞         C  2 6 0 3 12        C  2 6 0 3 12        C  2 6 0 3 5
D  ∞ ∞ 1 0 2         D  ∞ ∞ 1 0 2         D  ∞ ∞ 1 0 2         D  3 7 1 0 2         D  3 7 1 0 2
E  1 ∞ ∞ 4 0         E  1 5 ∞ 4 0         E  1 5 6 4 0         E  1 5 6 4 0         E  1 5 5 4 0
```
Examples of updates: D(1)[C][B] = C→A→B = 2 + 4 = 6; D(2)[A][E] = A→B→E = 4 + 6 = 10; D(4)[A][E] = A→D→E = 5 + 2 = 7; D(4)[E][C] = E→D→C = 4 + 1 = 5. Via E (k = 5) nothing changes.

**Levitin example:** W = [[0, ∞, 3, ∞], [2, 0, ∞, ∞], [∞, 7, 0, 1], [6, ∞, ∞, 0]] ⇒ final D = [[0, 10, 3, 4], [2, 0, 5, 6], [7, 7, 0, 1], [6, 16, 9, 0]].

---

## 9. Maximum flow (Ford–Fulkerson)
**Flow network:** directed graph, capacity c(u,v) ≥ 0, source s, sink t. A flow f satisfies:
1. **Capacity constraint:** 0 ≤ f(u,v) ≤ c(u,v).
2. **Flow conservation:** for every vertex except s, t: flow in = flow out.
Value |f| = total flow out of s. Goal: maximum |f|.

- **Residual graph** G_f: residual capacity c_f(u,v) = c(u,v) − f(u,v) forward, plus f(u,v) backward (lets you undo flow).
- **Augmenting path:** an s→t path in G_f; push the **bottleneck** (min residual capacity) along it.
```
FORD-FULKERSON(G, s, t)
  f = 0 on all edges
  while there is an augmenting path p in G_f
     b = min residual capacity on p
     for each edge (u,v) on p: f(u,v) += b (or decrease the reverse flow)
  return f
```
- Time **O(E·|f*|)** with integer capacities (each augmentation adds ≥ 1). **Edmonds–Karp** = choose the shortest augmenting path by BFS ⇒ **O(V·E²)**, independent of capacities.
- **Max-flow min-cut theorem:** the value of a maximum flow equals the capacity of a minimum s–t cut. Stop when no augmenting path exists; the vertices reachable from s in G_f form the min cut's source side.

**Example:** s→A 10, s→B 5, A→B 15, A→C 9, B→D 8, C→D 15, C→t 10, D→t 10, D→A 6.
| Augmenting path (BFS) | Bottleneck | Total flow |
|---|---|---|
| s→A→C→t | min(10, 9, 10) = 9 | 9 |
| s→B→D→t | min(5, 8, 10) = 5 | 14 |
| s→A→B→D→t | min(1, 15, 3, 5) = 1 | 15 |
No more augmenting path (both edges out of s are saturated). **Max flow = 15** = capacity of the cut {s} | {A, B, C, D, t} = 10 + 5.

Applications: network bandwidth, bipartite matching (job assignment), traffic, airline scheduling, image segmentation.

### 9-0. ★ The teacher's Lecture 26-B, "Maximum Flow Complete with Examples" (22 slides, read in full)

**Definitions in her words.** Flow network G = (V, E, c, s, t) with c(u, v) ≥ 0 and c(u, v) = 0 for non-edges. Capacity constraint 0 ≤ f(u, v) ≤ c(u, v) (an edge with f = c is saturated). Conservation: inflow = outflow at every vertex except s and t. Value |f| = Σ f(s, v) − Σ f(v, s). Residual capacity c_f(u, v) = c(u, v) − f(u, v) on a forward edge, f(v, u) on a backward edge, 0 otherwise; G_f keeps only edges with c_f > 0. Augmenting path = any simple s–t path in G_f; bottleneck c_f(p) = the smallest residual on it; augmenting adds c_f(p) on forward edges and subtracts it on backward ones, so |f| strictly increases. Ford–Fulkerson is called a "method" because it leaves the choice of path open.

**Her 4-node worked example:** s→A 10, s→B 10, A→B 2, A→t 4, B→t 10.

| Iteration | Path | Bottleneck | Total |
|---|---|---|---|
| 1 | s→A→B→t | min(10, 2, 10) = 2 | 2 |
| 2 | s→A→t | min(8, 4) = 4 | 6 |
| 3 | s→B→t | min(10, 8) = 8 | **14** |

Stops because A→t and B→t are both full. Min cut S = {s, A, B}, T = {t}: c(A, t) + c(B, t) = 4 + 10 = 14 = |f|. Final flows s→A 6, s→B 8, A→B 2, A→t 4, B→t 10. Her Edmonds–Karp code output on the same graph takes only 2 steps (s→A→t 4, then s→B→t 10), because BFS skips the 3-hop path.

Her matrix form (order s, A, B, t): residual R = C − F + Fᵀ. Final F = [[0,6,8,0],[0,0,2,4],[0,0,0,10],[0,0,0,0]], final R = [[0,4,2,0],[6,0,0,0],[8,2,0,0],[0,4,10,0]]; the t column of R is all zeros, so nothing more can reach t.

**Cuts and the theorem.** An s–t cut splits V into S (with s) and T (with t); its capacity counts only edges from S to T. For any flow and any cut, |f| = f(S, T) ≤ c(S, T). Max-flow min-cut theorem, three equivalent conditions: (1) f is a maximum flow, (2) G_f has no s–t path, (3) |f| = c(S, T) where S = vertices reachable from s in G_f.

**Applications on her slide:** telecom routing, supply chains, bipartite matching (add a super-source and super-sink with unit capacities), image segmentation as a min cut.

**Complexity part.** Total time = number of augmentations × cost per augmentation; with adjacency lists and twin (reverse-edge) pointers one augmentation costs O(E). Naive FF can gain only 1 unit per step, so O(E·|f*|), pseudo-polynomial, and with irrational capacities it may not terminate.

| Algorithm | Idea | Worst case | Strength |
|---|---|---|---|
| Ford–Fulkerson (naive) | any path, e.g. DFS | O(E·\|f*\|) | simple; fast when \|f*\| is tiny |
| Edmonds–Karp | shortest path by BFS | O(V·E²) | strongly polynomial |
| Capacity scaling | fattest paths first | O(E² log U) | huge capacity range U |
| Dinic | BFS level graph + DFS blocking flow | O(V²·E); O(E√V) for unit capacities | many augmentations per phase |
| Push–relabel (FIFO) | local pushes + height labels | O(V³) | dense graphs, E ≈ V² |

**Her adversarial example:** s→A, s→B, A→t, B→t all 1000 and A→B 1. Naive DFS alternates s→A→B→t and s→B→A→t (using the backward edge), 1 unit each, so 2,000 iterations; Edmonds–Karp takes s→A→t and s→B→t, 2 iterations. Max flow 2000.

**Her selection guide:** Edmonds–Karp for teaching, prototypes and small graphs (|V| < 500); Dinic as the general choice for sparse or medium graphs and bipartite matching; push–relabel for very dense graphs or parallel machines. Match the algorithm to density (E vs V²) and the capacity range U. Sparse graphs (E = O(V)): Dinic and EK both about O(V³); dense graphs (E = Θ(V²)): O(VE²) becomes O(V⁵), so push–relabel's O(V³) wins.

### 9a. ★ The teacher's own 7-node worked example (Lecture 26-C, 6 slides, read in full)

Source 1, sink 7. Edges: **1→2 7, 1→3 10, 2→3 1, 2→4 3, 2→5 5, 3→4 2, 3→6 7, 4→5 3, 4→6 2, 5→6 2, 5→7 10, 6→7 4.** Her first remark: the flow cannot exceed min(capacity out of 1, capacity into 7) = min(17, 14) = 14.

| Iteration | Augmenting path | Bottleneck | Total | Edges that become blocked |
|---|---|---|---|---|
| 1 | 1→2→5→7 | min(7, 5, 10) = 5 | 5 | 2→5 |
| 2 | 1→3→6→7 | min(10, 7, 4) = 4 | 9 | 6→7 |
| 3 | 1→2→4→5→7 | min(2, 3, 3, 5) = 2 | 11 | 1→2 |
| 4 | 1→3→4→5→7 | min(6, 2, 1, 3) = 1 | 12 | 4→5 |

**Why it stops (her termination check):** 6→7 is full, so any new path must enter 7 through 5; both edges into 5 (2→5 and 4→5) are full, so 5 and 7 are cut off. **Max flow = 12.**

**Min cut:** in the final residual graph, 1 reaches 3 (residual 5), 3 reaches 4 (1) and 6 (3), and 4 reaches 2 through the backward edge (2). So S = {1, 2, 3, 4, 6}, T = {5, 7}. Cut edges 2→5 (5) + 4→5 (3) + 6→7 (4) = **12 = max flow**, which proves it optimal.

Final flows: 1→2 7/7, 1→3 5/10, 2→3 0/1, 2→4 2/3, 2→5 5/5, 3→4 1/2, 3→6 4/7, 4→5 3/3, 4→6 0/2, 5→6 0/2, 5→7 8/10, 6→7 4/4. Unused edges: 2→3, 4→6, 5→6. Conservation check from her slide: node 2 in 7, out 2 + 5; node 3 in 5, out 1 + 4; node 4 in 2 + 1, out 3; into 7: 8 + 4 = 12.

(These four paths are also the shortest-path-first order, so this trace counts as Edmonds–Karp as well as Ford–Fulkerson, as her slide says.)

### 9b. ★ Same network, three methods (this term's Assignment 4 part 3 asked for max flow "with three methods")

The class had three max-flow lectures (26, 26-B and the 7-node worked example 26-C, which is solved exactly as the teacher did it in §9a above), so expect a max-flow question. The network below is an extra practice network (not from her slides) for practising all three methods:

```
Edges (capacity): s→A 10, s→B 5, s→C 15, A→B 4, A→D 9, A→E 15, B→C 4, B→E 8,
                  C→E 16, E→D 15, D→t 10, E→t 10
```

**Method 1 — Ford–Fulkerson with DFS augmenting paths** (neighbours tried in order s, A, B, C, D, E, t). Any augmenting path is allowed; paths may use **reverse (residual) edges**:
| # | Augmenting path | Bottleneck | Total |
|---|---|---|---|
| 1 | s→A→B→C→E→D→t | 4 | 4 |
| 2 | s→A→D→E→t (D→E is the reverse of E→D, cancels 4 units sent earlier) | 4 | 8 |
| 3 | s→A→D→t | 2 | 10 |
| 4 | s→B→A→D→t (B→A is the reverse of A→B) | 3 | 13 |
| 5 | s→B→A→E→D→t | 1 | 14 |
| 6 | s→B→E→t | 1 | 15 |
| 7 | s→C→B→E→t (C→B reverses B→C) | 4 | 19 |
| 8 | s→C→E→t | 1 | 20 |
DFS can wander and needs many augmentations (worst case O(E·f*)).

**Method 2 — Edmonds–Karp (BFS = shortest augmenting path first):**
| # | Path | Bottleneck | Total |
|---|---|---|---|
| 1 | s→A→D→t | min(10, 9, 10) = 9 | 9 |
| 2 | s→A→E→t | min(1, 15, 10) = 1 | 10 |
| 3 | s→B→E→t | min(5, 8, 9) = 5 | 15 |
| 4 | s→C→E→t | min(15, 16, 4) = 4 | 19 |
| 5 | s→C→E→D→t | min(11, 12, 15, 1) = 1 | 20 |
Only 5 augmentations; O(V·E²) guaranteed.

**Method 3 — Dinic's algorithm (level graph + blocking flow), O(V²·E):**
- Phase 1: BFS levels s:0, A/B/C:1, D/E:2, t:3. Using only edges from level i to i+1, push a blocking flow: s→A→D→t 9, s→A→E→t 1, s→B→E→t 5, s→C→E→t 4 ⇒ 19.
- Phase 2: new levels in the residual graph s:0, C:1, E:2, D:3, t:4 (A and B are now only reachable through reverse edges at level 3): s→C→E→D→t 1 ⇒ 20.
- Phase 3: t unreachable ⇒ stop.

**All three give max flow = 20.** Final flow on edges: s→A 10, s→B 5, s→C 5, A→D 9, A→E 1, B→E 5, C→E 5, E→D 1, D→t 10, E→t 10 (A→B, B→C carry 0).
**Min cut:** vertices reachable from s in the final residual graph = {s, A, B, C, D, E}; cut edges D→t (10) + E→t (10) = **20** = max flow ✔ (max-flow min-cut theorem).

**Verification checklist for an answer:** every edge flow ≤ capacity; at every middle vertex inflow = outflow (e.g. E: in A 1 + B 5 + C 5 = 11, out D 1 + t 10 = 11 ✔); value = flow out of s = flow into t.

---

### 9c. ★ The teacher's own Home Task 10 network (Assignment 4 part 3), solved three ways

Home Task 10 (10 Dec, due 17 Dec, 40 marks) gave this network: **S→A 12, S→B 10, A→B 4, A→C 8, B→D 7, C→B 3, C→D 5, C→T 10, D→T 12**. Source S, sink T.

**Ford–Fulkerson with DFS paths** (neighbours tried in alphabetical order):

| Step | Augmenting path | Bottleneck | Total |
|---|---|---|---|
| 1 | S→A→B→D→T | min(12, 4, 7, 12) = 4 | 4 |
| 2 | S→A→C→B→D→T | min(8, 8, 3, 3, 8) = 3 | 7 |
| 3 | S→A→C→D→T | min(5, 5, 5, 5) = 5 | 12 |
| 4 | S→B→**C**→T | min(10, 3, 10) = 3 | **15** |

Step 4 goes B→C along the **backward residual edge** of C→B (capacity 3 after step 2), so it cancels the 3 units sent on C→B in step 2. This is the step examiners look for: write the backward edge explicitly.

Final flow: S→A 12, S→B 3, A→B 4, A→C 8, B→D 7, C→B 0, C→D 5, C→T 3, D→T 12.

**Edmonds–Karp (BFS shortest paths):** S→A→C→T (8), then S→B→D→T (7). Total **15** in two augmentations. Final flow: S→A 8, S→B 7, A→C 8, B→D 7, C→T 8, D→T 7, others 0.

**Dinic:** one phase. Level graph: S = 0; A, B = 1; C, D = 2; T = 3. Blocking flow: S→A→C→T (8) + S→B→D→T (7) = 15. The next BFS cannot reach T, so stop. **Max flow 15.**

All three give 15 with different flows on individual edges, which is the answer to the homework's "why can two algorithms give the same value but different execution": the max-flow value is unique, the flow assignment and the number of augmentations are not.

**Minimum cut:** in the final residual graph only S, A, B are reachable from S. $X = \{S, A, B\}$, $Y = \{C, D, T\}$. Edges from X to Y: A→C 8 and B→D 7 (C→B goes from Y to X and is not counted). Cut capacity $8 + 7 = 15$ = max flow, which verifies the max-flow min-cut theorem. The bottleneck is the middle layer A→C and B→D.

**Short answers for the rest of Home Task 10:**
- *Max-flow problem:* send as much flow as possible from source to sink without exceeding any edge capacity, with flow conserved at every other node. *Capacity constraint:* $0 \le f(u,v) \le c(u,v)$. *Conservation:* inflow = outflow at every vertex except S and T (if inflow exceeded outflow at a node, flow would be lost or stored there, which a valid flow does not allow). *Residual capacity:* $c_f(u,v) = c(u,v) - f(u,v)$ forward and $f(u,v)$ backward. *Augmenting path:* an S→T path in the residual graph with every residual capacity > 0. *Min cut:* a partition (X, Y) with S ∈ X, T ∈ Y minimising the total capacity of edges from X to Y. *Theorem:* max flow value = min cut capacity.
- *Residual vs original network:* the original shows capacities; the residual shows how much more can be pushed forward and how much can be undone (backward edges).
- *Applications:* traffic/road and pipeline capacity, bipartite matching (jobs to workers), image segmentation, airline scheduling, bandwidth routing in computer networks (maximum data rate between two routers).
- *What affects running time:* number of vertices and edges, size of capacities (for basic FF), and how augmenting paths are chosen. Shortest paths (BFS) bound the number of augmentations by $O(VE)$, so Edmonds–Karp is polynomial and independent of capacities.
- *Comparison table:*

| | Ford–Fulkerson | Edmonds–Karp | Dinic |
|---|---|---|---|
| Path choice | Any augmenting path (usually DFS) | Shortest path (BFS) | All shortest paths at once in a level graph |
| Technique | Residual graph + DFS | Residual graph + BFS | BFS level graph + DFS blocking flow |
| Time | $O(E\cdot f^*)$ (integer capacities) | $O(VE^2)$ | $O(V^2E)$ |
| Depends on capacities | Yes (may not terminate with irrational capacities) | No | No |
| Suits | Small networks with small integer capacities | General sparse networks | Large or dense networks, unit-capacity graphs |

- *Network A (10 vertices, 20 edges) vs B (100 vertices, 500 edges):* B is far more expensive: Edmonds–Karp bound $VE^2$ is $10\cdot400 = 4{,}000$ for A vs $100\cdot250{,}000 = 25{,}000{,}000$ for B. For a large network recommend **Dinic** (or Edmonds–Karp if simplicity matters), never basic FF with large capacities.

## 10. Other graph algorithms to recognize
| Algorithm | Problem | Technique | Time |
|---|---|---|---|
| Dijkstra | single-source shortest paths, w ≥ 0 | greedy | O((V+E) log V) |
| Bellman–Ford | single-source, negative edges allowed | DP | O(VE) |
| Floyd | all-pairs | DP | Θ(V³) |
| Warshall | transitive closure | DP | Θ(V³) |
| Prim / Kruskal | minimum spanning tree | greedy | O(E log V) |
| Ford–Fulkerson / Edmonds–Karp | max flow | augmenting paths | O(E f*) / O(VE²) |
