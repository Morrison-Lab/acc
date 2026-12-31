# P and NP

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 01:23:54 (PST)

Some problems have fast algorithms; for others, the best known algorithms take time that grows exponentially with the size of the input. This page defines the [class P](p-and-np.llms.md#def-class-p) of problems with fast algorithms, and the [class NP](p-and-np.llms.md#def-class-np) of problems whose yes answers can be checked fast, measuring speed with [asymptotic notation](asymptotic-notation.llms.md).

## 1 Decision problems and running time

> **NOTE:**
>
> **Definition 1 (Decision problem)** A **decision problem** asks a yes-or-no question about an input. Write each input as a binary string $x \in \{0, 1\}^*$, the set of finite strings of binary digits, and write $|x|$ for its length. The decision problem is then the set $L \subseteq \{0, 1\}^*$ of inputs whose answer is yes, and an algorithm **decides** $L$ if, on every input $x$, it [halts](models-of-computation.llms.md#def-turing-machine) and outputs $1$ if $x \in L$ and $0$ if $x \notin L$. Arora and Barak ([2009, chap. 1](#ref-arora2009computational)) call such a set $L$ a *language*.

> **NOTE:**
>
> **Definition 2 (Runs in time** $T(n)$, polynomial time) Let $T$ be a function from the nonnegative integers to the nonnegative integers. An algorithm **runs in time** $T(n)$ if its [running time](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html#def-running-time) is at most $T(n)$ for every $n$, that is, if on every input $x$ it [halts](models-of-computation.llms.md#def-turing-machine) within $T(|x|)$ steps. It runs in **polynomial time** if it runs in time $T(n)$ with $T(n) = {O\mathopen{}\left(n^c\right)\mathclose{}}$ for some constant $c$, where $O$ is [big-O notation](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o).

## 2 The class P

> **NOTE:**
>
> **Definition 3 (The class P)** **P** is the set of [decision problems](#def-decision-problem) that some algorithm [decides](models-of-computation.llms.md#def-tm-computes) in [polynomial time](#def-runs-in-time) ([Arora and Barak 2009, sec. 1.6](#ref-arora2009computational)).

> **NOTE:**
>
> *Remark 1* (What counts as an algorithm and a step). Arora and Barak ([2009, chap. 1](#ref-arora2009computational)) make “algorithm” precise as a [Turing machine](models-of-computation.llms.md#def-turing-machine), and count one step as one move of the machine. Read “algorithm” either way: as a Turing machine, or as any program for an ordinary computer, with one step per basic operation on a bounded number of bits. The two models can simulate each other with at most a polynomial increase in [running time](p-and-np.llms.md#def-running-time) ([Arora and Barak 2009, chap. 1](#ref-arora2009computational)), so they agree on which problems are in P.

> **NOTE:**
>
> **Definition 4 (The reachability problem PATH)** **PATH** is the [decision problem](#def-decision-problem) that asks: given a graph $G$ with $m$ vertices, stored as its $m \times m$ adjacency matrix, and two vertices $s$ and $t$, is there a path from $s$ to $t$?

> **NOTE:**
>
> **Example 1 (Reachability is in P)** Breadth-first search [decides](models-of-computation.llms.md#def-tm-computes) [PATH](#def-path). It starts at $s$, and, for each vertex it reaches, scans that vertex’s row of the matrix for neighbors not yet reached. It handles each vertex at most once and scans each row in ${O\mathopen{}\left(m\right)\mathclose{}}$ steps, so it takes ${O\mathopen{}\left(m^2\right)\mathclose{}}$ steps in all, and it answers yes exactly when it reaches $t$. The input has length at least $m^2$, so this [running time](p-and-np.llms.md#def-running-time) is ${O\mathopen{}\left(n\right)\mathclose{}}$ in the input length $n$, and PATH is in P ([Definition 3](#def-class-p)).
>
> Run this search on a graph of 7 vertices, from $s = 1$ to $t = 6$:
>
> Code: breadth-first search
>
> ``` downlit
> m <- 7
> edge_list <- rbind(
>   c(1, 2), c(1, 3), c(2, 4), c(3, 4), c(3, 5), c(4, 5), c(5, 6)
> )
> adjacency <- matrix(FALSE, m, m)
> adjacency[edge_list] <- TRUE
> adjacency[edge_list[, 2:1]] <- TRUE
>
> bfs_rounds <- function(adjacency, s) {
>   round <- rep(NA_integer_, nrow(adjacency))
>   round[s] <- 0L
>   queue <- s
>   while (length(queue) > 0) {
>     v <- queue[1]
>     queue <- queue[-1]
>     new <- which(adjacency[v, ] & is.na(round))
>     round[new] <- round[v] + 1L
>     queue <- c(queue, new)
>   }
>   round
> }
>
> rounds <- bfs_rounds(adjacency, s = 1)
> rounds
> #> [1]  0  1  1  2  2  3 NA
> ```
>
> The output gives the round in which the search reaches each vertex, and [Figure 1](#fig-path-bfs) draws those rounds on the graph.
>
> Code: draw the graph
>
> ``` downlit
> vertices <- tibble::tibble(
>   vertex = seq_len(m),
>   x = c(0, 1, 1, 2, 2, 3, 3),
>   y = c(0, 0.6, -0.6, 0.6, -0.6, -0.6, 0.6),
>   round = factor(dplyr::coalesce(as.character(rounds), "not reached"))
> )
> edges <- tibble::tibble(from = edge_list[, 1], to = edge_list[, 2]) |>
>   dplyr::mutate(
>     x = vertices$x[from], y = vertices$y[from],
>     xend = vertices$x[to], yend = vertices$y[to]
>   )
>
> ggplot2::ggplot() +
>   ggplot2::geom_segment(
>     data = edges,
>     ggplot2::aes(x = x, y = y, xend = xend, yend = yend)
>   ) +
>   ggplot2::geom_point(
>     data = vertices,
>     ggplot2::aes(x = x, y = y, fill = round),
>     shape = 21, size = 10, stroke = 1
>   ) +
>   ggplot2::geom_text(
>     data = vertices,
>     ggplot2::aes(x = x, y = y, label = vertex)
>   ) +
>   ggplot2::scale_fill_manual(
>     values = c(
>       `0` = "#4292c6", `1` = "#6baed6", `2` = "#9ecae1",
>       `3` = "#c6dbef", `not reached` = "white"
>     ),
>     name = "round"
>   ) +
>   ggplot2::scale_x_continuous(expand = ggplot2::expansion(add = 0.25)) +
>   ggplot2::scale_y_continuous(expand = ggplot2::expansion(add = 0.25)) +
>   ggplot2::coord_equal() +
>   ggplot2::theme_void()
> ```
>
> [![A graph of 7 numbered vertices. Vertex 1 is joined to 2 and 3, vertex 4 to 2 and 3, vertex 5 to 3 and 4, and vertex 6 to 5; vertex 7 has no edges. The vertices are shaded by the round in which the search reaches them: 1 in round 0, 2 and 3 in round 1, 4 and 5 in round 2, 6 in round 3, and vertex 7 is not reached.](p-and-np_files/figure-html/fig-path-bfs-1.png)](p-and-np_files/figure-html/fig-path-bfs-1.png "Figure 1: Breadth-first search from s = 1 on a graph of 7 vertices. Each vertex shows the round in which the search reaches it. The search reaches t = 6 in round 3, so it answers yes. It never reaches vertex 7.")
>
> Figure 1: Breadth-first search from $s = 1$ on a graph of 7 vertices. Each vertex shows the round in which the search reaches it. The search reaches $t = 6$ in round 3, so it answers yes. It never reaches vertex 7.

## 3 The class NP

> **NOTE:**
>
> **Definition 5 (The class NP)** A [decision problem](#def-decision-problem) $L$ is in **NP** if there are a polynomial $q$ and an algorithm $V$, the *verifier*, which takes two binary strings $x$ and $u$ as input and [runs in time polynomial](p-and-np.llms.md#def-runs-in-time) in $|x|$, such that for every $x \in \{0, 1\}^*$,
>
> $$x \in L
> \quad \text{if and only if} \quad
> V(x, u) = 1 \text{ for some } u \in \{0, 1\}^{q(|x|)}.$$
>
> A string $u$ with $V(x, u) = 1$ is a *certificate* for $x$ ([Arora and Barak 2009, sec. 2.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Remark 2* (NP means checkable, not solvable). For a problem in NP ([Definition 5](#def-class-np)), a yes answer always has a short proof that can be checked quickly, though nothing says the proof is easy to find.

> **NOTE:**
>
> **Definition 6 (The independent set problem INDSET)** An *independent set* in a graph is a set of vertices no two of which are joined by an edge. The [decision problem](p-and-np.llms.md#def-decision-problem) **INDSET** asks: given a graph $G$ with $m$ vertices, stored as its adjacency matrix, and an integer $k \ge 0$, does $G$ have an independent set of $k$ vertices?

> **NOTE:**
>
> **Example 2 (Independent set is in NP)** Let $x$ be an input to [INDSET](#def-indset), with a graph of $m$ vertices. Its adjacency matrix has $m^2 \ge m$ entries, so $m \le |x|$. Take $q(n) = n$ in [Definition 5](#def-class-np), so a certificate $u$ has $|x|$ binary digits. Its first $m$ digits mark the vertices of a proposed independent set, and the verifier ignores the rest. The verifier checks that $k$ of those $m$ digits are $1$ and that no two marked vertices are adjacent. That takes ${O\mathopen{}\left(m^2\right)\mathclose{}}$ lookups in the adjacency matrix, which is polynomial in $|x|$. $G$ has an independent set of $k$ vertices exactly when some such $u$ passes, so INDSET is in NP ([Definition 5](#def-class-np)).
>
> [Figure 2](#fig-indset-certificate) shows a certificate for one input.
>
> Show code
>
> ``` downlit
> m <- 6
> angle <- pi / 2 - 2 * pi * (seq_len(m) - 1) / m
> vertices <- tibble::tibble(
>   vertex = seq_len(m),
>   x = cos(angle),
>   y = sin(angle),
>   marked = vertex %in% c(1, 3, 5)
> )
> edges <- tibble::tibble(from = seq_len(m), to = c(2:m, 1)) |>
>   dplyr::mutate(
>     x = vertices$x[from], y = vertices$y[from],
>     xend = vertices$x[to], yend = vertices$y[to]
>   )
>
> ggplot2::ggplot() +
>   ggplot2::geom_segment(
>     data = edges,
>     ggplot2::aes(x = x, y = y, xend = xend, yend = yend)
>   ) +
>   ggplot2::geom_point(
>     data = vertices,
>     ggplot2::aes(x = x, y = y, fill = marked),
>     shape = 21, size = 10, stroke = 1
>   ) +
>   ggplot2::geom_text(
>     data = vertices,
>     ggplot2::aes(x = x, y = y, label = vertex)
>   ) +
>   ggplot2::scale_fill_manual(
>     values = c(`TRUE` = "steelblue", `FALSE` = "white"),
>     labels = c(`TRUE` = "marked", `FALSE` = "not marked"),
>     name = NULL
>   ) +
>   ggplot2::scale_x_continuous(expand = ggplot2::expansion(add = 0.25)) +
>   ggplot2::scale_y_continuous(expand = ggplot2::expansion(add = 0.25)) +
>   ggplot2::coord_equal() +
>   ggplot2::theme_void()
> ```
>
> [![Six vertices numbered 1 to 6 placed on a hexagon, each joined to its two neighbors. Vertices 1, 3 and 5 are filled and vertices 2, 4 and 6 are hollow.](p-and-np_files/figure-html/fig-indset-certificate-1.png)](p-and-np_files/figure-html/fig-indset-certificate-1.png "Figure 2: A certificate for INDSET on the cycle of 6 vertices with k = 3. The certificate marks vertices 1, 3 and 5 (filled). No edge joins two marked vertices, so the verifier accepts.")
>
> Figure 2: A certificate for INDSET on the cycle of 6 vertices with $k = 3$. The certificate marks vertices 1, 3 and 5 (filled). No edge joins two marked vertices, so the verifier accepts.
>
> No [polynomial-time](p-and-np.llms.md#def-runs-in-time) algorithm that [decides](models-of-computation.llms.md#def-tm-computes) INDSET is known. Arora and Barak ([2009, sec. 2.1](#ref-arora2009computational)) use the same example.

> **NOTE:**
>
> **Theorem 1 (P is contained in NP)** Every [decision problem](p-and-np.llms.md#def-decision-problem) in P ([Definition 3](#def-class-p)) is in NP ([Definition 5](#def-class-np)).

> **NOTE:**
>
> *Proof*. Let an algorithm $A$ decide $L$ in [polynomial time](p-and-np.llms.md#def-runs-in-time). Take $q(n) = 0$, so the only certificate is the empty string, and let the verifier $V(x, u)$ ignore $u$ and return $A(x)$. $V$ runs in polynomial time, and $V(x, u) = 1$ exactly when $x \in L$.

> **NOTE:**
>
> *Remark 3* (The P versus NP question). Whether $\mathrm{P}= \mathrm{NP}$ is open: no one has shown that some problem in NP lies outside P, or found [polynomial-time](p-and-np.llms.md#def-runs-in-time) algorithms for every problem in NP ([Arora and Barak 2009, sec. 2.7](#ref-arora2009computational)). Most researchers expect the classes to differ, which would mean that, for some problems, checking a proposed answer is much easier than finding one.

## 4 Exercises

> **NOTE:**
>
> **Exercise 1 (Composite numbers are in NP)** Let COMPOSITE be the [decision problem](#def-decision-problem) whose yes inputs are the binary representations of the integers $m$ that have a divisor $d$ with $1 < d < m$. Show that COMPOSITE is in [NP](#def-class-np).

> **NOTE:**
>
> *Solution 1*. Take $q(n) = n$, and read a certificate $u$ of length ${\mathopen{}\left|x\right|\mathclose{}}$ as the binary representation of a number $d$, with leading zeros allowed. The verifier $V(x, u)$ outputs $1$ when $x$ represents a number $m$, $1 < d < m$, and $d$ divides $m$, and outputs $0$ otherwise. Long division of $m$ by $d$ takes ${O\mathopen{}\left({\mathopen{}\left|x\right|\mathclose{}}^2\right)\mathclose{}}$ bit operations, and the comparisons take ${O\mathopen{}\left({\mathopen{}\left|x\right|\mathclose{}}\right)\mathclose{}}$, so $V$ [runs in polynomial time](#def-runs-in-time). If $x$ is a yes input, its divisor $d$ is less than $m$, so it has at most ${\mathopen{}\left|x\right|\mathclose{}}$ binary digits and some certificate $u$ represents it. If $x$ is a no input, no $d$ passes the check, so $V(x, u) = 0$ for every $u$.

## Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, secs. 1.6 and 2.1](#ref-arora2009computational)): the classes P and NP. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

## References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Back to top
