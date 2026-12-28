# Approximation algorithms

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-27 16:30:45 (PST)

Many of the best answers that data analysis asks for, such as the [sparsest regression that fits](reductions.llms.md#rem-best-subset-hard), belong to [NP-hard](reductions.llms.md#def-np-complete) problems. No [polynomial-time](p-and-np.llms.md#def-runs-in-time) algorithm is known for any of them. An algorithm can still be useful for such a problem if it is fast and its answer is close to the best. How close can be proved, even though the best answer is unknown. Finding a smallest [vertex cover](reductions.llms.md#def-vertex-cover) of a graph shows how.

# 1 Measuring how close an answer is

> **NOTE:**
>
> **Definition 1 (Vertex cover number)** Let $G$ be a graph. The **vertex cover number** of $G$, denoted $\tau(G)$, is the number of vertices in a smallest [vertex cover](reductions.llms.md#def-vertex-cover) of $G$ ([Wikipedia contributors 2026c](#ref-wikipedia_vertex_cover)):
>
> $$\tau(G) = \min {{\mathopen{}\left\{{\mathopen{}\left|C\right|\mathclose{}} : C \text{ is a vertex cover of } G\right\}\mathclose{}}}.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (The vertex cover number of a karate club’s network)** Zachary recorded which members of a university karate club met outside the club ([Zachary 1977](#ref-zachary1977information)). The network has 34 members and 78 pairs who met ([Wikipedia contributors 2026d](#ref-wikipedia_zacharys_karate_club)). The members are the vertices of a graph $G$, and an edge joins each pair who met. In a [vertex cover](reductions.llms.md#def-vertex-cover) of this graph, at least one member of each pair is chosen. An organizer who briefs the chosen members has then briefed someone from every pair.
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
> **Definition 3 (Maximal matching)** A [matching](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-matching) in a graph is a set of edges no two of which share an end. A matching $M$ is a **maximal matching** if no edge of the graph can be added to it, so that every edge of the graph shares an end with some edge of $M$ ([Wikipedia contributors 2026b](#ref-wikipedia_maximal_matching)).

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

# Further reading

> **NOTE:**
>
> - Cormen et al. ([2009, chap. 35](#ref-cormen2009introduction)): [approximation algorithms](approximation-algorithms.llms.md#def-approximation-algorithm) for [vertex cover](reductions.llms.md#def-vertex-cover) and other hard problems.
> - Williamson and Shmoys ([2011](#ref-williamson2011design)): a whole book on [approximation algorithms](approximation-algorithms.llms.md#def-approximation-algorithm).

# References

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Wikipedia contributors. 2026a. *Approximation Algorithm — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Approximation_algorithm>.

Wikipedia contributors. 2026b. *Matching (Graph Theory) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Matching_(graph_theory)>.

Wikipedia contributors. 2026c. *Vertex Cover — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Vertex_cover>.

Wikipedia contributors. 2026d. *Zachary’s Karate Club — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Zachary%27s_karate_club>.

Williamson, David P., and David B. Shmoys. 2011. *The Design of Approximation Algorithms*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511921735>.

Zachary, Wayne W. 1977. “An Information Flow Model for Conflict and Fission in Small Groups.” *Journal of Anthropological Research* 33 (4): 452–73. <https://doi.org/10.1086/jar.33.4.3629752>.

Back to top
