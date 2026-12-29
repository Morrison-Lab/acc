# Approximation algorithms

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-28 19:24:20 (PST)

Many of the best answers that data analysis asks for, such as the [sparsest regression that fits](reductions.llms.md#rem-best-subset-hard), belong to [NP-hard](reductions.llms.md#def-np-complete) problems. No [polynomial-time](p-and-np.llms.md#def-runs-in-time) algorithm is known for any of them. There are three ways to get a good answer anyway:

- a simple rule whose worst case can be proved,
- a convex relaxation, which is an easier problem whose answer is then rounded,
- a [greedy search](#def-greedy-degree-search), which takes the best-looking step each time.

One problem shows all three: finding a smallest [vertex cover](reductions.llms.md#def-vertex-cover) of a graph. Each method comes with a proof of how far from the best its answer can be.

# 1 Measuring how close an answer is

> **NOTE:**
>
> **Definition 1 (Vertex cover number)** Let $G$ be a graph. The **vertex cover number** of $G$, denoted $\tau(G)$, is the number of vertices in a smallest [vertex cover](reductions.llms.md#def-vertex-cover) of $G$ ([Wikipedia contributors 2026d](#ref-wikipedia_vertex_cover)):
>
> $$\tau(G) = \min {{\mathopen{}\left\{{\mathopen{}\left|C\right|\mathclose{}} : C \text{ is a vertex cover of } G\right\}\mathclose{}}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (The vertex cover number of a karate club’s network)** Zachary recorded which members of a university karate club met outside the club ([Zachary 1977](#ref-zachary1977information)). The network has 34 members and 78 pairs who met ([Wikipedia contributors 2026e](#ref-wikipedia_zacharys_karate_club)). The members are the vertices of a graph $G$, and an edge joins each pair who met. In a [vertex cover](reductions.llms.md#def-vertex-cover) of this graph, at least one member of each pair is chosen. An organizer who briefs the chosen members has then briefed someone from every pair.
>
> The first pairs in the data are:
>
> Show code
>
> ``` downlit
> club <- igraph::make_graph("Zachary")
> ends <- igraph::as_edgelist(club)
> n_members <- igraph::vcount(club)
> n_pairs <- igraph::ecount(club)
>
> positions <- igraph::layout_with_kk(club)
> members <- tibble::tibble(
>   member = seq_len(n_members),
>   x = positions[, 2],
>   y = positions[, 1]
> )
> pairs <- tibble::tibble(
>   first = ends[, 1],
>   second = ends[, 2],
>   x = members$x[first],
>   y = members$y[first],
>   xend = members$x[second],
>   yend = members$y[second]
> )
>
> head(pairs[c("first", "second")], 3)
> ```
>
> An integer programming solver looks for the fewest members with at least one from each pair:
>
> Show code
>
> ``` downlit
> # One row per pair, one column per member: 1 if the member is in the pair.
> incidence <- matrix(0, nrow = n_pairs, ncol = n_members)
> incidence[cbind(seq_len(n_pairs), ends[, 1])] <- 1
> incidence[cbind(seq_len(n_pairs), ends[, 2])] <- 1
>
> smallest <- lpSolve::lp(
>   "min", rep(1, n_members), incidence, ">=", rep(1, n_pairs),
>   all.bin = TRUE
> )
> cover_number <- sum(smallest$solution)
> smallest
> #> Success: the objective function is 14
> ```
>
> Show code
>
> ``` downlit
> line_ends <- ggplot2::aes(xend = xend, yend = yend, linewidth = thick)
> labels <- ggplot2::geom_text(ggplot2::aes(label = member), size = 3)
> network <- ggplot2::ggplot(members, ggplot2::aes(x = x, y = y)) +
>   ggplot2::scale_linewidth_manual(
>     values = c(`TRUE` = 2.5, `FALSE` = 0.4),
>     guide = "none"
>   ) +
>   ggplot2::coord_equal() +
>   ggplot2::theme_void() +
>   ggplot2::theme(legend.position = "bottom")
>
> draw_cover <- function(value, thick = FALSE) {
>   lines <- dplyr::mutate(pairs, thick = thick)
>   value <- factor(value)
>   network +
>     ggplot2::geom_segment(line_ends, data = lines, color = "gray60") +
>     ggplot2::geom_point(ggplot2::aes(fill = value), shape = 21, size = 6) +
>     labels
> }
>
> draw_cover(smallest$solution) +
>   ggplot2::scale_fill_manual(
>     values = c(`1` = "skyblue", `0` = "white"),
>     labels = c(`1` = "in the cover", `0` = "not in the cover"),
>     name = NULL
>   )
> ```
>
> [![A network of 34 numbered circles. Members 1 and 34 have the most lines. The 14 filled circles include both of them, and every line has a filled circle at one end or at both.](approximation-algorithms_files/figure-html/fig-karate-smallest-cover-1.png)](approximation-algorithms_files/figure-html/fig-karate-smallest-cover-1.png "Figure 1: A smallest vertex cover of the karate club’s network. Each circle is a member, and each line joins two members who met outside the club. The filled members form the cover.")
>
> Figure 1: A smallest vertex cover of the karate club’s network. Each circle is a member, and each line joins two members who met outside the club. The filled members form the cover.
>
> [Figure 1](#fig-karate-smallest-cover) shows the cover that the solver found. It has 14 members, and the solver reports that no cover is smaller, so by [Equation 1](#eq-vertex-cover-number)
>
> $$\tau(G) = 14.
> \tag{2}$$

> **NOTE:**
>
> *Remark 1* (Finding a smallest cover is NP-hard). An algorithm that computes the [vertex cover number](#def-vertex-cover-number) $\tau(G)$ also [decides](models-of-computation.llms.md#def-tm-computes) [VERTEX-COVER](reductions.llms.md#def-vertex-cover): the answer for $(G, k)$ is yes exactly when $\tau(G) \le k$. [INDSET](p-and-np.llms.md#def-indset) [reduces](reductions.llms.md#def-reduction) to VERTEX-COVER by the [solution on independent sets and covers](reductions.llms.md#sol-indset-to-vertex-cover), and INDSET is [NP-complete](reductions.llms.md#thm-indset-np-complete), so VERTEX-COVER is [NP-hard](reductions.llms.md#def-np-complete). If the algorithm ran in [polynomial time](p-and-np.llms.md#def-runs-in-time), then [P would equal NP](reductions.llms.md#thm-np-complete-in-p).
>
> The solver behind [Example 1](#exm-vertex-cover-number) is fast on 34 vertices, but no known solver has a polynomial bound on its [running time](p-and-np.llms.md#def-running-time) for every graph.

> **NOTE:**
>
> **Definition 2 (Approximation algorithm)** Suppose that a problem asks, for each input $x$, for a solution of smallest cost, and let $\text{OPT}(x)$ denote that smallest cost. Let $A(x)$ denote the cost of the solution that an algorithm $A$ returns for the input $x$, and let $\rho \ge 1$. $A$ is a $\rho$-approximation algorithm for the problem if it [runs in polynomial time](p-and-np.llms.md#def-runs-in-time) and its cost is at most $\rho$ times the smallest cost on every input ([Wikipedia contributors 2026a](#ref-wikipedia_approximation_algorithm)):
>
> $$A(x) \le \rho \cdot \text{OPT}(x)
> \quad \text{for every } x.
> \tag{3}$$

> **NOTE:**
>
> **Example 2 (Choosing every vertex is not an approximation algorithm)** For [vertex cover](reductions.llms.md#def-vertex-cover), the input is a graph with at least one edge, and the cost of a cover is its number of vertices. So the smallest cost for a graph $G$ is its [vertex cover number](#def-vertex-cover-number):
>
> $$\text{OPT}(G) = \tau(G).
> \tag{4}$$
>
> Let $A$ be the algorithm that returns every vertex of $G$. It is fast, and its answer is a vertex cover. Let $G$ be a star: one center joined to each of $\ell$ other vertices. The center alone covers every edge, so $\tau(G) = 1$, while $A$ returns all $\ell + 1$ vertices:
>
> $$\frac{A(G)}{\text{OPT}(G)} = \frac{\ell + 1}{1} = \ell + 1.
> \tag{5}$$
>
> Whatever number $\rho$ is claimed, a star with $\ell \ge \rho$ breaks [Equation 3](#eq-approximation-algorithm). So $A$ is not a $\rho$-approximation algorithm for any $\rho$.

# 2 Taking both ends of an edge

> **NOTE:**
>
> **Definition 3 (Maximal matching)** A [matching](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-matching) in a graph is a set of edges no two of which share an end. A matching $M$ is a **maximal matching** if no edge of the graph can be added to it, so that every edge of the graph shares an end with some edge of $M$ ([Wikipedia contributors 2026c](#ref-wikipedia_maximal_matching)).

> **NOTE:**
>
> **Example 3 (Two maximal matchings of one path)** [Figure 2](#fig-path-matchings) shows a [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path) with the four vertices $a$, $b$, $c$, and $d$. Its edges are $ab$, $bc$, and $cd$.
>
> Show code
>
> ``` downlit
> panels <- c("one edge", "two edges")
> path_vertices <- tidyr::expand_grid(
>   matching = panels,
>   tibble::tibble(vertex = c("a", "b", "c", "d"), x = 1:4)
> ) |>
>   dplyr::mutate(end = matching == "two edges" | vertex %in% c("b", "c"))
> path_edges <- tidyr::expand_grid(matching = panels, x = 1:3) |>
>   dplyr::mutate(matched = (matching == "one edge") == (x == 2))
>
> ggplot2::ggplot(path_vertices, ggplot2::aes(x = x, y = 0)) +
>   ggplot2::geom_segment(
>     data = path_edges,
>     ggplot2::aes(xend = x + 1, yend = 0, linewidth = matched)
>   ) +
>   ggplot2::geom_point(ggplot2::aes(fill = end), shape = 21, size = 9) +
>   ggplot2::geom_text(ggplot2::aes(label = vertex)) +
>   ggplot2::scale_linewidth_manual(values = c(`TRUE` = 2, `FALSE` = 0.4)) +
>   ggplot2::scale_fill_manual(
>     values = c(`TRUE` = "skyblue", `FALSE` = "white")
>   ) +
>   ggplot2::scale_x_continuous(expand = ggplot2::expansion(add = 0.4)) +
>   ggplot2::facet_wrap(ggplot2::vars(matching)) +
>   ggplot2::theme_void() +
>   ggplot2::theme(legend.position = "none")
> ```
>
> [![Two copies of a path a, b, c, d. On the left only the middle edge is thick, and b and c are filled. On the right the two outer edges are thick, and all four vertices are filled.](approximation-algorithms_files/figure-html/fig-path-matchings-1.png)](approximation-algorithms_files/figure-html/fig-path-matchings-1.png "Figure 2: Two maximal matchings of a path with four vertices. Thick lines are the edges of the matching, and filled vertices are the ends of those edges.")
>
> Figure 2: Two maximal matchings of a path with four vertices. Thick lines are the edges of the matching, and filled vertices are the ends of those edges.
>
> ${\mathopen{}\left\{bc\right\}\mathclose{}}$ is a [maximal matching](#def-maximal-matching), because $ab$ shares $b$ with it and $cd$ shares $c$ with it. ${\mathopen{}\left\{ab, cd\right\}\mathclose{}}$ is a maximal matching too, because $bc$ shares an end with both of its edges. ${\mathopen{}\left\{ab\right\}\mathclose{}}$ is a [matching](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-matching) that is not [maximal](#def-maximal-matching), since $cd$ can be added. So two maximal matchings of one graph can have different numbers of edges.

> **NOTE:**
>
> **Exercise 1 (Comparing a matching with a cover)** Let $M$ be a [matching](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-matching) in a graph $G$, and let $\tau(G)$ be the [vertex cover number](#def-vertex-cover-number) of $G$.
>
> Show that ${\mathopen{}\left|M\right|\mathclose{}} \le \tau(G)$.

> **NOTE:**
>
> *Solution 1*. Let $C$ be a [vertex cover](reductions.llms.md#def-vertex-cover) of $G$ with $\tau(G)$ vertices. $C$ contains at least one end of every edge of $M$. Pick one such end for each edge. No two edges of $M$ share an end, so the ${\mathopen{}\left|M\right|\mathclose{}}$ picked vertices are all different. They all belong to $C$, so
>
> $${\mathopen{}\left|M\right|\mathclose{}} \le {\mathopen{}\left|C\right|\mathclose{}} = \tau(G).
> \tag{6}$$

> **NOTE:**
>
> **Theorem 1 (A matching is no larger than a cover)** If $M$ is a [matching](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-matching) in a graph $G$, then $M$ is no larger than a smallest [vertex cover](reductions.llms.md#def-vertex-cover) of $G$, whose size is the [vertex cover number](#def-vertex-cover-number) $\tau(G)$:
>
> $${\mathopen{}\left|M\right|\mathclose{}} \le \tau(G).
> \tag{7}$$

> **NOTE:**
>
> *Proof*. By the solution to [Exercise 1](#exr-matching-lower-bound).

> **NOTE:**
>
> **Example 4 (A matching in the karate club)** Go through the pairs of the [karate club’s network](#exm-vertex-cover-number) in order, and keep a pair when neither of its members is in a pair kept before. The kept pairs form a [maximal matching](#def-maximal-matching): a pair that was skipped shares a member with a kept pair.
>
> Show code
>
> ``` downlit
> matched <- rep(0, n_members)
> kept <- rep(FALSE, n_pairs)
> for (pair in seq_len(n_pairs)) {
>   if (all(matched[ends[pair, ]] == 0)) {
>     matched[ends[pair, ]] <- 1
>     kept[pair] <- TRUE
>   }
> }
>
> draw_cover(matched, thick = kept) +
>   ggplot2::scale_fill_manual(
>     values = c(`1` = "skyblue", `0` = "white"),
>     labels = c(`1` = "in a kept pair", `0` = "in no kept pair"),
>     name = NULL
>   )
> ```
>
> [![The network of 34 numbered circles, with 11 thick lines that share no circle. The 22 circles at their ends are filled, and the other 12 are white. No line joins two white circles.](approximation-algorithms_files/figure-html/fig-karate-matching-1.png)](approximation-algorithms_files/figure-html/fig-karate-matching-1.png "Figure 3: A maximal matching in the karate club’s network. Thick lines join the kept pairs, and the filled members belong to them.")
>
> Figure 3: A maximal matching in the karate club’s network. Thick lines join the kept pairs, and the filled members belong to them.
>
> The [matching](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-matching) $M$ in [Figure 3](#fig-karate-matching) has 11 pairs, so by [Theorem 1](#thm-matching-lower-bound)
>
> $$\tau(G) \ge {\mathopen{}\left|M\right|\mathclose{}} = 11.
> \tag{8}$$
>
> The true value, from [Example 1](#exm-vertex-cover-number), is 14.

> **NOTE:**
>
> **Exercise 2 (Covering a graph with the ends of a matching)** Let $M$ be a [maximal matching](#def-maximal-matching) in a graph $G$, and let $C$ be the set of all ends of the edges of $M$.
>
> Show that $C$ is a [vertex cover](reductions.llms.md#def-vertex-cover) of $G$ with at most $2 \tau(G)$ vertices, where $\tau(G)$ is the [vertex cover number](#def-vertex-cover-number).

> **NOTE:**
>
> *Solution 2*. Every edge of $G$ shares an end with some edge of $M$, because $M$ is [maximal](#def-maximal-matching). That shared end is in $C$, so $C$ is a [vertex cover](reductions.llms.md#def-vertex-cover).
>
> Each edge of $M$ has two ends, and no two edges of $M$ share one. By [Theorem 1](#thm-matching-lower-bound), $M$ has at most $\tau(G)$ edges, so
>
> $$\begin{aligned}
> {\mathopen{}\left|C\right|\mathclose{}}
> &= 2 {\mathopen{}\left|M\right|\mathclose{}} && \text{(two ends for each edge)} \\
> &\le 2 \tau(G) && \text{(a matching is no larger than a cover).}
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> **Theorem 2 (The ends of a maximal matching form a cover at most twice the smallest)** Let $M$ be a [maximal matching](#def-maximal-matching) in a graph $G$. The set $C$ of the ends of its edges is a [vertex cover](reductions.llms.md#def-vertex-cover), at most twice the [vertex cover number](#def-vertex-cover-number):
>
> $${\mathopen{}\left|C\right|\mathclose{}} \le 2 \tau(G).
> \tag{10}$$

> **NOTE:**
>
> *Proof*. By the solution to [Exercise 2](#exr-matching-cover).

> **NOTE:**
>
> **Example 5 (Briefing both members of every kept pair)** Going through the edges once and keeping each one that shares no end with a kept edge takes [polynomial time](p-and-np.llms.md#def-runs-in-time). So by [Theorem 2](#thm-matching-cover), returning the ends of the kept edges is a [2-approximation algorithm](#def-approximation-algorithm) for [vertex cover](reductions.llms.md#def-vertex-cover).
>
> In the karate club, the set $C$ of ends of the kept edges is the 22 filled members of [Figure 3](#fig-karate-matching). The [vertex cover number](#def-vertex-cover-number) is 14, so the ratio is
>
> $$\frac{{\mathopen{}\left|C\right|\mathclose{}}}{\tau(G)} = \frac{22}{14} \approx 1.57.
> \tag{11}$$
>
> The factor 2 cannot be improved for this algorithm. On the [path](https://morrison-lab.github.io/dsc/chapters/walks.html#def-graph-path) in [Figure 2](#fig-path-matchings), the vertices $b$ and $c$ cover every edge, and no single vertex does, so $\tau(G) = 2$. When the algorithm keeps $ab$ and $cd$, it returns all four vertices, exactly twice as many.

# 3 Relaxing the problem and rounding

> **NOTE:**
>
> **Definition 4 (Linear relaxation of vertex cover)** Let $G$ be a graph with vertices $1, \dots, m$. A set $C$ of vertices can be written as numbers $x_1, \dots, x_m$, where $x_v = 1$ if $v$ is in $C$ and $x_v = 0$ if not. The **linear relaxation** of [vertex cover](reductions.llms.md#def-vertex-cover) lets each $x_v$ be any number from 0 to 1 ([Williamson and Shmoys 2011](#ref-williamson2011design); [Wikipedia contributors 2026b](#ref-wikipedia_linear_programming_relaxation)). Its smallest total is denoted $\tau^*(G)$:
>
> $$\tau^*(G) = \min_{x_1, \dots, x_m} \sum_{v=1}^{m} x_v,
> \tag{12}$$
>
> where the [minimum](https://morrison-lab.github.io/mds/algebra-basics.html#def-minimum) is over the $x_1, \dots, x_m$ that meet two conditions:
>
> - $x_v \in [0, 1]$ for every vertex $v$,
> - $x_u + x_v \ge 1$ for every edge $uv$.

> **NOTE:**
>
> **Example 6 (The linear relaxation on a triangle)** Let $G$ be a triangle: three vertices, each joined to the other two. One vertex leaves the opposite edge uncovered, and two vertices cover every edge, so the [vertex cover number](#def-vertex-cover-number) is $\tau(G) = 2$.
>
> In the [linear relaxation](#def-vertex-cover-relaxation), giving all three vertices the value $\frac{1}{2}$ meets both conditions, because the two ends of each edge add up to 1. No choice has a smaller total, as adding the conditions for the three edges shows:
>
> $$\begin{aligned}
> & 2 \mathopen{}\left(x_1 + x_2 + x_3\right)\mathclose{} \\
> &= \mathopen{}\left(x_1 + x_2\right)\mathclose{} + \mathopen{}\left(x_2 + x_3\right)\mathclose{} + \mathopen{}\left(x_1 + x_3\right)\mathclose{} && \text{(each vertex is on two edges)} \\
> &\ge 1 + 1 + 1 && \text{(one condition for each edge)} \\
> &= 3.
> \end{aligned}
> \tag{13}$$
>
> So $\tau^*(G) = \frac{3}{2}$, which is less than $\tau(G) = 2$. Taking half of every vertex is not a real cover, but it is allowed in the relaxation.

> **NOTE:**
>
> **Exercise 3 (Comparing the relaxation with a real cover)** Let $\tau(G)$ be the [vertex cover number](#def-vertex-cover-number) of a graph $G$, and let $\tau^*(G)$ be the smallest total in its [linear relaxation](#def-vertex-cover-relaxation).
>
> Show that $\tau^*(G) \le \tau(G)$.

> **NOTE:**
>
> *Solution 3*. Let $C$ be a [vertex cover](reductions.llms.md#def-vertex-cover) with $\tau(G)$ vertices. Set $x_v = 1$ for each $v$ in $C$ and $x_v = 0$ for every other vertex. Each $x_v$ is between 0 and 1. Every edge $uv$ has an end in $C$, so $x_u + x_v \ge 1$. These numbers meet both conditions of the [linear relaxation](#def-vertex-cover-relaxation), so its smallest total is no larger than theirs:
>
> $$\begin{aligned}
> \tau^*(G)
> &\le \sum_{v=1}^{m} x_v && \text{(smallest total)} \\
> &= {\mathopen{}\left|C\right|\mathclose{}} && \text{(each vertex of $C$ adds 1)} \\
> &= \tau(G) && \text{(choice of $C$).}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> **Theorem 3 (The linear relaxation gives a lower bound)** The smallest total in the [linear relaxation](#def-vertex-cover-relaxation) is a lower bound for the [vertex cover number](#def-vertex-cover-number):
>
> $$\tau^*(G) \le \tau(G).
> \tag{15}$$

> **NOTE:**
>
> *Proof*. By the solution to [Exercise 3](#exr-relaxation-lower-bound).

> **NOTE:**
>
> **Example 7 (Proving that 14 members is the fewest)** The [linear relaxation](#def-vertex-cover-relaxation) is a linear program: its total and its conditions are linear in $x_1, \dots, x_m$. Linear programs can be solved in [polynomial time](p-and-np.llms.md#def-runs-in-time) ([Wikipedia contributors 2026b](#ref-wikipedia_linear_programming_relaxation)). [Figure 4](#fig-karate-relaxation) shows a solution for the [karate club](#exm-vertex-cover-number).
>
> Show code
>
> ``` downlit
> relaxed <- lpSolve::lp(
>   "min", rep(1, n_members), incidence, ">=", rep(1, n_pairs)
> )
> x_relaxed <- round(relaxed$solution, 6)
>
> draw_cover(x_relaxed) +
>   ggplot2::scale_fill_manual(
>     values = c(`0` = "white", `0.5` = "khaki", `1` = "skyblue"),
>     name = "value"
>   )
> ```
>
> [![The network of 34 numbered circles in three colors. A few well-connected members, among them 1 and 34, have the value 1. A group of 13 members has the value one half. The rest have the value 0, and no line joins two of them.](approximation-algorithms_files/figure-html/fig-karate-relaxation-1.png)](approximation-algorithms_files/figure-html/fig-karate-relaxation-1.png "Figure 4: A solution of the linear relaxation for the karate club’s network. The color of each member v shows the value x_v.")
>
> Figure 4: A solution of the linear relaxation for the karate club’s network. The color of each member $v$ shows the value $x_v$.
>
> The total is $\tau^*(G) = 13.5$, so by [Theorem 3](#thm-relaxation-lower-bound)
>
> $$\tau(G) \ge 13.5.
> \tag{16}$$
>
> A number of members is an integer, so every cover has at least 14 members. The cover in [Figure 1](#fig-karate-smallest-cover) has exactly 14. So it is a smallest cover, and the relaxation has proved it. This bound is closer than the 11 that the [matching](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-matching) gave in [Example 4](#exm-matching-lower-bound).

> **NOTE:**
>
> **Exercise 4 (Rounding the relaxed solution)** Let $x_1, \dots, x_m$ be a solution of the [linear relaxation](#def-vertex-cover-relaxation) for a graph $G$, with total $\tau^*(G)$, and let $C$ be the set of the vertices $v$ with $x_v \ge \frac{1}{2}$.
>
> Show that $C$ is a [vertex cover](reductions.llms.md#def-vertex-cover) with at most $2 \tau(G)$ vertices, where $\tau(G)$ is the [vertex cover number](#def-vertex-cover-number).

> **NOTE:**
>
> *Solution 4*. For every edge $uv$, the [linear relaxation](#def-vertex-cover-relaxation) requires $x_u + x_v \ge 1$. Two numbers below $\frac{1}{2}$ add up to less than 1, so $x_u$ or $x_v$ is at least $\frac{1}{2}$, and that end is in $C$. So $C$ is a [vertex cover](reductions.llms.md#def-vertex-cover).
>
> For its size, each $v$ in $C$ has $2 x_v \ge 1$. By [Theorem 3](#thm-relaxation-lower-bound), the relaxed total is at most $\tau(G)$, so
>
> $$\begin{aligned}
> {\mathopen{}\left|C\right|\mathclose{}}
> &= \sum_{v \in C} 1 && \text{(one for each vertex)} \\
> &\le \sum_{v \in C} 2 x_v && \text{($2 x_v \ge 1$ on $C$)} \\
> &\le 2 \sum_{v=1}^{m} x_v && \text{(every $x_v \ge 0$)} \\
> &= 2 \tau^*(G) && \text{(the $x_v$ have the smallest total)} \\
> &\le 2 \tau(G) && \text{(the relaxation is a lower bound).}
> \end{aligned}
> \tag{17}$$

> **NOTE:**
>
> **Theorem 4 (Rounding the linear relaxation gives a cover at most twice the smallest)** Let $x_1, \dots, x_m$ be a solution of the [linear relaxation](#def-vertex-cover-relaxation) for a graph $G$. Rounding it to the set $C$ of the vertices whose value $x_v$ is at least $\frac{1}{2}$ gives a [vertex cover](reductions.llms.md#def-vertex-cover) at most twice the [vertex cover number](#def-vertex-cover-number):
>
> $${\mathopen{}\left|C\right|\mathclose{}} \le 2 \tau(G).
> \tag{18}$$

> **NOTE:**
>
> *Proof*. By the solution to [Exercise 4](#exr-rounding-cover).

> **NOTE:**
>
> **Example 8 (Rounding the relaxation for the karate club)** In [Figure 4](#fig-karate-relaxation), 7 members have $x_v = 1$ and 13 have $x_v = \frac{1}{2}$. Rounding keeps all of them, so the cover $C$ has
>
> $$\begin{aligned}
> {\mathopen{}\left|C\right|\mathclose{}} &= 7 + 13 \\
> &= 20
> \end{aligned}
> \tag{19}$$
>
> members. [Theorem 4](#thm-rounding-cover) allows as many as $2 \tau(G) = 28$. Solving the relaxation and rounding is a second [2-approximation algorithm](#def-approximation-algorithm).
>
> The relaxation also says how good the answer is on this one graph. Without knowing $\tau(G)$, the bound $\tau(G) \ge 14$ from [Example 7](#exm-relaxation-lower-bound) shows that this cover is at most $20 / 14 \approx 1.43$ times the smallest.

> **NOTE:**
>
> *Remark 2* (The lasso relaxes best-subset selection). [Relaxing a hard problem](#def-vertex-cover-relaxation) also helps in regression. [Best-subset selection](reductions.llms.md#rem-best-subset-hard) counts the nonzero coefficients in a vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$, and this count is not a [convex function](https://morrison-lab.github.io/mds/algebra-convexity.html#def-convex-function) of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$. The lasso replaces the count by the sum of the absolute values of the coefficients, which is a convex function of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$. Like the [linear relaxation of vertex cover](#def-vertex-cover-relaxation), it trades a hard problem for one that fast algorithms solve. The lasso’s answer is not always the best subset, just as the rounded cover in [Example 8](#exm-rounding-cover) is not a smallest cover.

# 4 Searching greedily

> **NOTE:**
>
> **Definition 5 (Greedy degree search)** The **greedy degree search** for a [vertex cover](reductions.llms.md#def-vertex-cover) of a graph $G$ builds a set $C$ in steps:
>
> 1.  Start with $C$ empty.
> 2.  If every edge of $G$ has an end in $C$, return $C$.
> 3.  Otherwise, add to $C$ a vertex that is an end of the most edges with no end in $C$, and go back to step 2.
>
> Any vertex may be chosen among those tied for the most edges.

> **NOTE:**
>
> **Example 9 (Greedy degree search in the karate club)** [Figure 5](#fig-karate-greedy) follows the [greedy degree search](#def-greedy-degree-search) in the [karate club’s network](#exm-vertex-cover-number).
>
> Show code
>
> ``` downlit
> uncovered <- incidence
> added <- integer(0)
> left <- n_pairs
> while (nrow(uncovered) > 0) {
>   best <- which.max(colSums(uncovered))
>   uncovered <- uncovered[uncovered[, best] == 0, , drop = FALSE]
>   added <- c(added, best)
>   left <- c(left, nrow(uncovered))
> }
> steps <- tibble::tibble(
>   step = seq_along(left) - 1,
>   left = left,
>   member = c("", added)
> )
>
> ggplot2::ggplot(steps, ggplot2::aes(x = step, y = left)) +
>   ggplot2::geom_line() +
>   ggplot2::geom_point() +
>   ggplot2::geom_text(ggplot2::aes(label = member), nudge_x = 0.3, nudge_y = 4) +
>   ggplot2::labs(x = "step", y = "uncovered pairs") +
>   ggplot2::theme_minimal()
> ```
>
> [![A falling curve that starts at 78 pairs before the first step. The first two steps add members 34 and 1 and cover more than 30 pairs. Later steps cover fewer and fewer pairs, and none are left after step 14.](approximation-algorithms_files/figure-html/fig-karate-greedy-1.png)](approximation-algorithms_files/figure-html/fig-karate-greedy-1.png "Figure 5: Pairs left uncovered in the karate club’s network after each step of the greedy degree search. The label at each step is the member added.")
>
> Figure 5: Pairs left uncovered in the karate club’s network after each step of the greedy degree search. The label at each step is the member added.
>
> The search stops after 14 steps, so it returns a set $C$ with
>
> $$\begin{aligned}
> {\mathopen{}\left|C\right|\mathclose{}} &= 14 \\
> &= \tau(G).
> \end{aligned}
> \tag{20}$$
>
> By the bound in [Example 7](#exm-relaxation-lower-bound), no cover is smaller. On this graph the greedy degree search does better than both [2-approximation algorithms](#def-approximation-algorithm).

> **NOTE:**
>
> **Exercise 5 (A graph that misleads the greedy degree search)** Let $r$ be a positive integer, and let $q = 2^r$. The graph $G_q$ has these layers:
>
> - a set $L$ of $q$ vertices,
> - for each $i = 2, \dots, q$, a set $R_i$ of $\mathopen{}\left\lfloor q / i\right\rfloor\mathclose{}$ further vertices, each joined to $i$ vertices of $L$, so that no two vertices of $R_i$ are joined to the same vertex of $L$.
>
> *Hint:* the [greedy degree search](#def-greedy-degree-search) adds the whole of $R_q$ first, then $R_{q - 1}$, and so on down to $R_2$.
>
> Show that the greedy degree search on $G_q$ returns more than $q \mathopen{}\left(\frac{r}{2} - 1\right)\mathclose{}$ vertices.

> **NOTE:**
>
> *Solution 5*. *The order of the search.* Suppose that the [greedy degree search](#def-greedy-degree-search) has added all of $R_q, \dots, R_{i + 1}$ and nothing else. The uncovered edges then go from $L$ to $R_2, \dots, R_i$.
>
> - **In** $R_i$: each vertex is an end of $i$ uncovered edges.
> - **In** $R_j$ with $j < i$: each vertex is an end of $j$ of them, which is fewer.
> - **In** $L$: each vertex is joined to at most one vertex in each of $R_2, \dots, R_i$, so it is an end of at most $i - 1$ of them, which is fewer.
>
> So the search adds a vertex of $R_i$. That covers no edge of the other vertices of $R_i$, and it never raises a count elsewhere, so the search goes on until all of $R_i$ is added. Starting from $i = q$ and going down to $i = 2$, it adds every vertex outside $L$, and then every edge is covered.
>
> *The number of vertices.* Let $C$ be the set that the search returns. Then
>
> $$\begin{aligned}
> {\mathopen{}\left|C\right|\mathclose{}}
> &= \sum_{i = 2}^q \mathopen{}\left\lfloor\frac{q}{i}\right\rfloor\mathclose{} && \text{(sizes of $R_2, \dots, R_q$)} \\
> &> \sum_{i = 2}^q \mathopen{}\left(\frac{q}{i} - 1\right)\mathclose{} && \text{($\mathopen{}\left\lfloor t\right\rfloor\mathclose{} > t - 1$ for every $t$)} \\
> &= q \sum_{i = 2}^q \frac{1}{i} - q + 1 && \text{($q - 1$ terms)} \\
> &> q \mathopen{}\left(\sum_{i = 2}^q \frac{1}{i} - 1\right)\mathclose{} && \text{(drop the 1).}
> \end{aligned}
> \tag{21}$$
>
> For the last sum, split $2, \dots, 2^r$ into $r$ blocks, where block $j$ holds the integers from $2^{j - 1} + 1$ to $2^j$. Block $j$ has $2^{j - 1}$ terms, each at least $1 / 2^j$, so
>
> $$\begin{aligned}
> \sum_{i = 2}^q \frac{1}{i}
> &\ge \sum_{j=1}^{r} 2^{j - 1} \cdot \frac{1}{2^j} && \text{(number of terms times the smallest term)} \\
> &= \frac{r}{2} && \text{($r$ terms of $\frac{1}{2}$).}
> \end{aligned}
> \tag{22}$$
>
> Together, [Equation 21](#eq-greedy-layers) and [Equation 22](#eq-harmonic-blocks) give
>
> $${\mathopen{}\left|C\right|\mathclose{}} > q \mathopen{}\left(\frac{r}{2} - 1\right)\mathclose{}.
> \tag{23}$$

> **NOTE:**
>
> **Theorem 5 (Greedy degree search has no constant approximation ratio)** For every number $\rho$ that is at least 1, there is a graph $G$ on which the [greedy degree search](#def-greedy-degree-search) returns a set $C$ more than $\rho$ times as large as the [vertex cover number](#def-vertex-cover-number):
>
> $${\mathopen{}\left|C\right|\mathclose{}} > \rho \cdot \tau(G).
> \tag{24}$$
>
> No constant $\rho$ makes the search a $\rho$-approximation algorithm.

> **NOTE:**
>
> *Proof*. Take an integer $r \ge 2 \rho + 2$. Let $G$ be the graph of [Exercise 5](#exr-greedy-no-constant-ratio) with $q = 2^r$. Every edge of $G$ has an end in $L$, so $L$ is a [vertex cover](reductions.llms.md#def-vertex-cover) with $q$ vertices. By the solution to [Exercise 5](#exr-greedy-no-constant-ratio),
>
> $$\begin{aligned}
> {\mathopen{}\left|C\right|\mathclose{}}
> &> q \mathopen{}\left(\frac{r}{2} - 1\right)\mathclose{} && \text{(size of the greedy cover)} \\
> &\ge q \rho && \text{($r \ge 2 \rho + 2$)} \\
> &\ge \rho \cdot \tau(G) && \text{($L$ is a cover of $q$ vertices).}
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Example 10 (The greedy degree search on a graph with six vertices in its first layer)** [Figure 6](#fig-greedy-layers) shows the graph of [Exercise 5](#exr-greedy-no-constant-ratio) built from $q = 6$ vertices in $L$. The construction works for any $q \ge 2$. Powers of 2 only made the sum easier to bound.
>
> Show code
>
> ``` downlit
> q <- 6
> layers <- tibble::tibble(degree = 2:q, size = q %/% degree) |>
>   tidyr::uncount(size, .id = "copy") |>
>   dplyr::mutate(x = seq(0.5, q + 0.5, length.out = dplyr::n()))
> layer_edges <- layers |>
>   tidyr::uncount(degree, .remove = FALSE, .id = "slot") |>
>   dplyr::mutate(bottom = (copy - 1) * degree + slot)
>
> ggplot2::ggplot(layers, ggplot2::aes(x = x, y = 1)) +
>   ggplot2::geom_segment(
>     data = layer_edges,
>     ggplot2::aes(xend = bottom, yend = 0),
>     color = "gray60"
>   ) +
>   ggplot2::geom_point(shape = 21, size = 9, fill = "skyblue") +
>   ggplot2::geom_text(ggplot2::aes(label = degree)) +
>   ggplot2::annotate(
>     "point",
>     x = seq_len(q), y = 0, shape = 21, size = 9, fill = "white"
>   ) +
>   ggplot2::scale_y_continuous(expand = ggplot2::expansion(add = 0.2)) +
>   ggplot2::theme_void()
> ```
>
> [![A graph with six white vertices in the bottom row and eight filled vertices in the top row. From left to right the top vertices are labeled 2, 2, 2, 3, 3, 4, 5 and 6, and each is joined to that many neighboring vertices of the bottom row.](approximation-algorithms_files/figure-html/fig-greedy-layers-1.png)](approximation-algorithms_files/figure-html/fig-greedy-layers-1.png "Figure 6: The layered graph with six vertices in L (bottom row). The greedy degree search adds the top row from right to left, where the number in each top vertex is its number of edges.")
>
> Figure 6: The layered graph with six vertices in $L$ (bottom row). The greedy degree search adds the top row from right to left, where the number in each top vertex is its number of edges.
>
> The [greedy degree search](#def-greedy-degree-search) returns the whole top row, while the bottom row already covers every edge:
>
> $$\begin{aligned}
> {\mathopen{}\left|C\right|\mathclose{}} &= 3 + 2 + 1 + 1 + 1 \\
> &= 8, \\
> \tau(G) &\le {\mathopen{}\left|L\right|\mathclose{}} \\
> &= 6.
> \end{aligned}
> \tag{26}$$
>
> The gap grows slowly. With $q = 1000$ vertices in $L$, the search returns 6,069 vertices, at least 6 times as many as needed.

# 5 Choosing a method

> **NOTE:**
>
> *Remark 3* (The method with the best answer had the worst guarantee). [Table 1](#tbl-approximation-methods) compares the three methods on the [karate club’s network](#exm-vertex-cover-number), whose [vertex cover number](#def-vertex-cover-number) is 14.
>
> | Method | Cover for the club | Lower bound for the club | Guarantee on every graph |
> |:---|---:|---:|:---|
> | [Ends of a maximal matching](#thm-matching-cover) | 22 | 11 | at most $2 \tau(G)$ |
> | [Linear relaxation, rounded](#thm-rounding-cover) | 20 | 14 | at most $2 \tau(G)$ |
> | [Greedy degree search](#thm-greedy-no-constant-ratio) | 14 | none | no constant factor |
>
> Table 1: The sizes and guarantees of three ways to find a [vertex cover](reductions.llms.md#def-vertex-cover) of a graph $G$.
>
> A guarantee is about the worst graph, and the graph at hand can be kinder. So run more than one method and keep the smallest cover. Compare it with the largest lower bound: here the greedy cover and the bound from the relaxation are both 14, which proves that the greedy cover is a smallest one.

> **NOTE:**
>
> *Remark 4* (Some approximations are NP-hard too). An [approximation algorithm](#def-approximation-algorithm) avoids the [hardness of the exact problem](#rem-vertex-cover-number-hard), but only up to a point. Dinur and Safra ([2005](#ref-dinur2005hardness)) proved that approximating the [vertex cover number](#def-vertex-cover-number) within a factor of 1.3606 is already [NP-hard](reductions.llms.md#def-np-complete). So unless P equals NP, no [polynomial-time](p-and-np.llms.md#def-runs-in-time) algorithm has a ratio of 1.36. No polynomial-time algorithm is known whose ratio is a constant below 2. Khot and Regev ([2008](#ref-khot2008vertex)) showed that none exists if a well-known open conjecture, the unique games conjecture, is true and P differs from NP.

# Further reading

> **NOTE:**
>
> - Cormen et al. ([2009, chap. 35](#ref-cormen2009introduction)): [approximation algorithms](approximation-algorithms.llms.md#def-approximation-algorithm) for [vertex cover](reductions.llms.md#def-vertex-cover) and other hard problems.
> - Williamson and Shmoys ([2011](#ref-williamson2011design)): a whole book on [approximation algorithms](approximation-algorithms.llms.md#def-approximation-algorithm).

# References

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Dinur, Irit, and Samuel Safra. 2005. “On the Hardness of Approximating Vertex Cover.” *Annals of Mathematics* 162 (1): 439–85. <https://doi.org/10.4007/annals.2005.162.439>.

Khot, Subhash, and Oded Regev. 2008. “Vertex Cover Might Be Hard to Approximate to Within $2 - \varepsilon$.” *Journal of Computer and System Sciences* 74 (3): 335–49. <https://doi.org/10.1016/j.jcss.2007.06.019>.

Wikipedia contributors. 2026a. *Approximation Algorithm — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Approximation_algorithm>.

Wikipedia contributors. 2026b. *Linear Programming Relaxation — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Linear_programming_relaxation>.

Wikipedia contributors. 2026c. *Matching (Graph Theory) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Matching_(graph_theory)>.

Wikipedia contributors. 2026d. *Vertex Cover — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Vertex_cover>.

Wikipedia contributors. 2026e. *Zachary’s Karate Club — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Zachary%27s_karate_club>.

Williamson, David P., and David B. Shmoys. 2011. *The Design of Approximation Algorithms*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511921735>.

Zachary, Wayne W. 1977. “An Information Flow Model for Conflict and Fission in Small Groups.” *Journal of Anthropological Research* 33 (4): 452–73. <https://doi.org/10.1086/jar.33.4.3629752>.

Back to top
