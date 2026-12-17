---
title: Recover a graph after the check coordinates have been scrambled
subject: Satisfiability
kind: partial
rank: 7
lean: none
summary: After dense XOR row scrambling, a triangle-seed procedure still recovers a verified graph representation of clique repair matrices and keeps exact repair costs; nonplanar compiled instances stay UNKNOWN, as Whitney's criterion predicts.
review: OFFICE_REVIEW.md
added: 2026-12-17
---
# Recover a graph after the check coordinates have been scrambled

The preceding repair-tree experiment had a family whose explicit syndrome tables are wide on every tree, while duplicate check rows reveal an ordinary graph problem. This experiment applies dense invertible XOR row operations so the duplicate signatures can disappear. The new input-only procedure still recovers a graph representation from column dependencies and verifies its entire linear map before optimizing any cost.

On the 20-vertex clique controls, all 190 repairs are recovered as graph edges from supports as large as 29 scrambled checks. Each tested clique needs one triangle seed. The solver receives the scrambled repair supports, the original nonnegative integer costs, and the target. The generator's row transformation, original graph and vertex names are withheld.

Run `python3 -B run_graphic_recovery.py --verify` from this directory. The replay uses only Python's standard library. [Exact results](graphic_results.json) · [Recognizer and graph optimizer](graphic_recovery.py) · [Generators and independent checks](run_graphic_recovery.py)

The recognizer returns a verified representation for every binary matrix representing the cycle matroid of a complete graph, including an injective embedding into a larger check space. It also handles independent columns. A general input can return UNKNOWN. A density obstruction proves NON_GRAPHIC on the Fano control. These statuses concern graph recognition. The outer optimization result remains UNKNOWN when the graph class or the enabled optimizer has insufficient coverage.

Let \(A\) contain the repair columns and let \(b\) be the target. The recovered certificate gives independent columns \(B\), a matrix \(C\) with at most two ones per column, and a target vector \(d\), satisfying

\[
A=BC,\qquad b=Bd.
\]

The verifier reconstructs every original repair and the target from the reported original basis-column indices. Independence of \(B\) gives

\[
Az=b\quad\Longleftrightarrow\quad Cz=d.
\]

The same selection vector \(z\) indexes the repairs in both expressions, so its integer cost \(\sum_j c_jz_j\) is unchanged. Column coordinates of weight two are graph edges. A weight-one column is an edge to one shared root vertex. The root receives the parity needed to make the graph's terminal set even.

The change acts on the checks. Mixing repair-selection variables would require separately transforming the cost function and preserving its binary domain.

The elementary discovery rule uses XOR triangles. After discarding zero vectors and retaining the cheapest representative of each identical nonzero vector, let \(S\) be the set of remaining column values. Look for \(a,b\in S\) with \(a+b\in S\), and propose

\[
B_{a,b}=\{a,b\}\cup
\{c\in S\setminus\{a,b,a+b\}:a+c\in S,\ b+c\in S\}.
\]

For a clique, the relation \(a+b\in S\) means the two edges share one endpoint. The excluded third triangle edge connects their other endpoints. Every additional vector satisfying both tests is an edge at the shared endpoint. Thus the candidate is exactly a spanning star, with \(n-1\) independent columns. In its coordinates, each clique edge uses one or two basis vectors.

An injective linear change of check coordinates preserves every tested XOR relation. The recovery therefore works without knowing the row transformation. The implementation tests triangle seeds until a certificate succeeds, and Gaussian elimination verifies each candidate. There are at most quadratically many seeds, each requiring polynomial work in the serialized input length. On matrices outside the guaranteed clique class, the final certificate supplies soundness even when the proposed star happens to succeed.

The graph costs are still exact integers. General minimum-weight \(T\)-joins have a polynomial matching algorithm, and the optional matching path reuses `mixed_repair.minimum_t_join` from the preceding `3sat-transformation-audit` directory when NetworkX is installed. The standard-library replay uses two exact subcases with explicit lower bounds.

* For two terminals, shortest-path distance labels provide a lower bound and a path attaining it.
* For a complete recovered graph, the code tests whether \(2c_{uv}=p_u+p_v\) for nonnegative integer doubled vertex potentials \(p_v\). Every \(T\)-join costs at least \(\frac12\sum_{v\in T}p_v\), because each terminal has positive odd degree. Pairing the terminals attains that value. The code checks both the potentials and the original selected repairs.

An unavailable general matching dependency leaves other weight/terminal combinations unresolved after graph recognition. The replay explicitly disables that optional path, so the saved results have the same behavior with or without NetworkX.

| Exact control | Outcome |
|---|---|
| Nine densely scrambled clique instances on 6, 12 and 20 vertices | All graph certificates and minimum costs pass. Vertex weights exceed \(2^{100}\), exercising integer bit lengths. |
| All six 12- and 20-vertex trials | No repeated nonzero check rows remain. Graph recovery still succeeds. |
| 180 random weighted two-terminal inputs on 3–5 clique vertices | Every optimum agrees with a separate exhaustive search over repair subsets. In 53 cases, a path costs less than the original direct edge. |
| Seven nonzero vectors of \(\mathbb F_2^3\), with scrambled checks | NON_GRAPHIC by the simple-graphic density bound. |
| Scrambled four-cycle incidence matrix | UNKNOWN. This triangle-based star procedure misses a graphic matroid with no triangles. |
| Recognized clique with unsupported enabled weight/terminal combination | Graph recognized, optimization UNKNOWN. |
| Target outside the column span | INFEASIBLE by Gaussian elimination. |
| Zero and duplicate columns, iterators, damaged certificates and invalid types | Original indices are preserved, cheapest parallel repair is selected, and invalid certificates or inputs are rejected. |

For the density bound, a simple graph of binary incidence rank \(r\) has at most \(\binom{r+1}{2}\) edges. In each component with \(v_i\) vertices its rank contribution is \(v_i-1\), and convexity concentrates the largest possible edge count in one component. Removing zero and parallel columns simplifies the represented matroid. The seven rank-three Fano columns exceed the resulting bound of six.

There is an established general theory of detecting hidden graph representations. Bixby and Cunningham's algorithm for converting linear programs to network problems uses binary graphic-matroid recognition. This prototype implements a small, independently checkable clique case and preserves the repair objective under its check-space map. [Bixby and Cunningham, Converting Linear Programs to Network Problems](https://doi.org/10.1287/moor.5.3.321)

The signed NAE compiler creates another limit. Its cycle-check matrix represents the cographic matroid of the interaction graph, because its kernel is the graph cut space. Whitney's planarity criterion says this cographic matroid is graphic exactly when the graph is planar. Thus a change of check basis alone cannot make every nonplanar compiled instance an ordinary graph-incidence problem. The criterion concerns the compiled representation and leaves other transformations available. [Whitney, Non-separable and Planar Graphs](https://www.math.ucdavis.edu/~saito/data/high-dimensions/whitney-graph.pdf)

The optional compiler smoke test, `python3 -B compiler_smoke.py`, uses the earlier audit-stage compiler. It builds desired interaction edges from paired signed NAE factors with private auxiliary variables, verifies the cycle matrix kernel against the cut space exhaustively, then scrambles the check coordinates. The \(K_4\) case recovers a graph and optimum repair cost two. The \(K_{3,3}\) and \(K_5\) cases return UNKNOWN, in accordance with the nonplanar obstruction. [Compiler cases](compiler_cases.json)
