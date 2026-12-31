# Hard fitting problems

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-30 19:54:45 (PST)

[Least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) has a fast exact algorithm, whose cost is counted on the page about [matrix operations](matrix-operations.llms.md#exm-least-squares-cost). A small change to a fitting problem can take that away. This page looks at three such problems:

- fitting a regression that uses only a few of its columns,
- splitting points into clusters,
- fitting a neural network with three nodes.

The first gets a full proof that it is [NP-hard](reductions.llms.md#def-np-complete), by a [reduction](reductions.llms.md#def-reduction) from a problem about covering a set.

# 1 Fitting with few coefficients

> **NOTE:**
>
> **Definition 1 (The sparse regression problem SPARSE-REGRESSION)** The [decision problem](p-and-np.llms.md#def-decision-problem) **SPARSE-REGRESSION** asks: given a matrix $\mathbf{X}\in \mathbb{R}^{n \times D}$ and a vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$ with rational entries, an integer $k \ge 0$, and a rational tolerance $\epsilon \ge 0$, is there a vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\in \mathbb{R}^D$ that meets two conditions?
>
> - At most $k$ entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ are nonzero.
> - The distance $\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}$ is at most $\epsilon$, where $\mathopen{}\left\lVert\cdot\right\rVert\mathclose{}$ is the [Euclidean norm](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm).

> **NOTE:**
>
> **Example 1 (Predicting fuel economy from few measurements)** R’s built-in `mtcars` data hold the fuel economy of 32 car models, in miles per gallon, and ten other measurements of each ([Henderson and Velleman 1981](#ref-henderson1981building)). Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ hold the fuel economies, and let the ten columns of $\mathbf{X}$ hold the other measurements. Subtract from $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ and from each column of $\mathbf{X}$ its own mean. Then $\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}$ says how far the fit is from the data.
>
> One way to answer [SPARSE-REGRESSION](#def-sparse-regression) is to try every set of columns. Ten columns have $2^{10} = 1024$ sets, so R can fit them all:
>
> Show code
>
> ``` downlit
> centered <- scale(mtcars, scale = FALSE)
> economy <- centered[, "mpg"]
> measurements <- centered[, colnames(centered) != "mpg"]
>
> fit_distance <- function(columns) {
>   fit <- stats::lm.fit(measurements[, columns, drop = FALSE], economy)
>   sqrt(sum(fit$residuals^2))
> }
>
> # One row per set of columns: TRUE if the column is in the set.
> membership <- as.matrix(expand.grid(rep(list(c(FALSE, TRUE)), 10)))
> subsets <- tibble::tibble(
>   size = rowSums(membership),
>   distance = apply(membership, 1, fit_distance)
> )
> nrow(subsets)
> #> [1] 1024
> ```
>
> Show code
>
> ``` downlit
> tolerance <- 14
> best <- dplyr::summarise(subsets, distance = min(distance), .by = size)
> ggplot2::ggplot(subsets, ggplot2::aes(x = size, y = distance)) +
>   ggplot2::geom_point(alpha = 0.2) +
>   ggplot2::geom_line(data = best, color = "steelblue") +
>   ggplot2::geom_point(data = best, color = "steelblue", size = 2.5) +
>   ggplot2::geom_hline(yintercept = tolerance, linetype = "dashed") +
>   ggplot2::scale_x_continuous(breaks = 0:10) +
>   ggplot2::expand_limits(y = 0) +
>   ggplot2::labs(
>     x = "Number of columns used, k",
>     y = "Distance from the data (miles per gallon)"
>   )
> ```
>
> [![Dots in eleven vertical strips, one for each number of columns from 0 to 10. The lowest dot falls from about 34 at size 0 to about 17 at size 1 and 14 at size 2, then slowly to about 12 at size 10. A dashed line at 14 passes just above the lowest dot of size 2.](hard-fitting-problems_files/figure-html/fig-car-subsets-1.png)](hard-fitting-problems_files/figure-html/fig-car-subsets-1.png "Figure 1: The distance from the data for all 1024 sets of columns of the car data. Each dot is one set. The line joins the best set of each size, and the dashed line is the tolerance \epsilon = 14.")
>
> Figure 1: The distance from the data for all 1024 sets of columns of the car data. Each dot is one set. The line joins the best set of each size, and the dashed line is the tolerance $\epsilon = 14$.
>
> [Figure 1](#fig-car-subsets) answers the question for the tolerance $\epsilon = 14$. The axis marks every size from 0 to 10, because a set has a whole number of columns. At this tolerance the answer is “no” for $k = 1$ and “yes” for $k = 2$. The best set of two columns holds the number of cylinders and the weight.
>
> Each further column doubles the number of sets. With 30 columns there are $2^{30}$ of them, more than a billion.

> **NOTE:**
>
> **Exercise 1 (Searching every subset of a fixed size)** Let $\mathbf{X}\in \mathbb{R}^{n \times D}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$, and fix the integer $k \ge 1$.
>
> Show that ${O\mathopen{}\left(n D^k\right)\mathclose{}}$ arithmetic operations are enough to find the smallest value of $\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}$ over the vectors $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ with at most $k$ nonzero entries.

> **NOTE:**
>
> *Solution 1*. A vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ with at most $k$ nonzero entries uses at most $k$ of the $D$ columns. Try every list of $k$ columns, with repeats allowed. Each of its $k$ places has $D$ choices, so there are $D^k$ lists, and every set of at most $k$ columns is on one of them.
>
> For one list, first drop each column that is a [linear combination](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-linear-combination) of the columns before it. The fits that the list can reach stay the same. Finding the best of these fits is a [least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) problem with at most $k$ coefficients. It takes ${O\mathopen{}\left(n k^2\right)\mathclose{}}$ operations by the [normal equations](matrix-operations.llms.md#exm-least-squares-cost), and dropping columns takes no more. Since $k$ is fixed, $k^2$ is a constant, and one list costs ${O\mathopen{}\left(n\right)\mathclose{}}$.
>
> The total cost is
>
> $$D^k \cdot {O\mathopen{}\left(n\right)\mathclose{}} = {O\mathopen{}\left(n D^k\right)\mathclose{}}.
> \tag{1}$$

> **NOTE:**
>
> **Theorem 1 (Searching every subset of a fixed size takes polynomially many operations)** Let $\mathbf{X}\in \mathbb{R}^{n \times D}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$. For each fixed integer $k \ge 1$, let $T(n, D)$ be the number of arithmetic operations that a search of every subset takes to find the smallest $\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}$ over the vectors $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ with at most $k$ nonzero entries. This count is [big-O](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o) of $n D^k$:
>
> $$T(n, D) = {O\mathopen{}\left(n D^k\right)\mathclose{}}.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. By the solution to [Exercise 1](#exr-fixed-size-subsets).

> **NOTE:**
>
> **Example 2 (Counting the small subsets of the car measurements)** The [car data](#exm-sparse-regression-cars) have $D = 10$ columns. There are ${\binom{10}{2}} = 45$ sets of two columns, fewer than the $D^2 = 100$ lists that [Theorem 1](#thm-fixed-size-subsets) counts. With $D = 100$ columns there would be $4950$ sets of two, which is still quick. But there would be about $1.7 \times 10^{13}$ sets of ten. The bound ${O\mathopen{}\left(n D^k\right)\mathclose{}}$ is a polynomial only while $k$ stays fixed, and in [SPARSE-REGRESSION](#def-sparse-regression) the integer $k$ is part of the input.

# 2 Covering a set exactly

> **NOTE:**
>
> **Definition 2 (Exact cover by 3-sets, EXACT-COVER)** The [decision problem](p-and-np.llms.md#def-decision-problem) **EXACT-COVER** asks: given an integer $q \ge 1$ and sets $S_1, \dots, S_m$ of three integers each, all from $1, \dots, 3q$, are there $q$ of the sets such that every integer from 1 to $3q$ is in exactly one of them ([Garey and Johnson 1979](#ref-garey1979computers); [Wikipedia contributors 2026](#ref-wikipedia_exact_cover))?

> **NOTE:**
>
> **Example 3 (Splitting six people into two teams)** Six people, numbered 1 to 6, are to form two teams of three. Only four teams are willing to work together:
>
> $$S_1 = {\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}, \quad
> S_2 = {\mathopen{}\left\{3, 4, 5\right\}\mathclose{}}, \quad
> S_3 = {\mathopen{}\left\{4, 5, 6\right\}\mathclose{}}, \quad
> S_4 = {\mathopen{}\left\{2, 5, 6\right\}\mathclose{}}.
> \tag{3}$$
>
> These four sets are an input to [EXACT-COVER](#def-exact-cover) with $q = 2$ and $m = 4$. [Figure 2](#fig-exact-cover) draws one column for each team. Its axes mark every team and every person, because each one is a column or a row of the grid.
>
> Show code
>
> ``` downlit
> teams <- list(c(1, 2, 3), c(3, 4, 5), c(4, 5, 6), c(2, 5, 6))
> teams_matrix <- sapply(teams, function(team) as.numeric(1:6 %in% team))
>
> cells <- expand.grid(person = 1:6, team = 1:4) |>
>   dplyr::mutate(
>     entry = as.vector(teams_matrix),
>     fill = dplyr::case_when(
>       entry == 0 ~ "white",
>       team %in% c(1, 3) ~ "skyblue",
>       TRUE ~ "gray85"
>     )
>   )
>
> ggplot2::ggplot(cells, ggplot2::aes(x = team, y = person)) +
>   ggplot2::geom_tile(ggplot2::aes(fill = fill), color = "gray50") +
>   ggplot2::geom_text(ggplot2::aes(label = entry)) +
>   ggplot2::scale_fill_identity() +
>   ggplot2::scale_x_continuous(breaks = 1:4, position = "top") +
>   ggplot2::scale_y_reverse(breaks = 1:6) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(x = "Team, j", y = "Person, i") +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(
>     panel.grid = ggplot2::element_blank(),
>     axis.title.x.top = ggplot2::element_text(
>       margin = ggplot2::margin(b = 8)
>     )
>   )
> ```
>
> [![A grid of six rows and four columns. Column 1 has a 1 in rows 1, 2, and 3, and column 3 in rows 4, 5, and 6. Both are blue, and together they have one 1 in every row. Columns 2 and 4 are gray, with a 1 in rows 3, 4, 5 and in rows 2, 5, 6.](hard-fitting-problems_files/figure-html/fig-exact-cover-1.png)](hard-fitting-problems_files/figure-html/fig-exact-cover-1.png "Figure 2: The four teams of three people. Column j has a 1 in the rows of the members of S_j. The two blue columns are the exact cover.")
>
> Figure 2: The four teams of three people. Column $j$ has a 1 in the rows of the members of $S_j$. The two blue columns are the exact cover.
>
> The answer is “yes”: $S_1$ and $S_3$ hold each person exactly once. No other two teams do, since person 1 is only in $S_1$, and $S_2$ and $S_4$ each share a member with $S_1$.

> **NOTE:**
>
> **Theorem 2 (Exact cover by 3-sets is NP-complete)** [EXACT-COVER](#def-exact-cover) is [NP-complete](reductions.llms.md#def-np-complete) ([Garey and Johnson 1979](#ref-garey1979computers); [Wikipedia contributors 2026](#ref-wikipedia_exact_cover)). It is in [NP](p-and-np.llms.md#def-class-np), and every problem $L$ in NP [reduces](reductions.llms.md#def-reduction) to it:
>
> $$L \le_p \text{EXACT-COVER}.
> \tag{4}$$

# 3 Turning a cover into a regression

> **NOTE:**
>
> **Exercise 2 (Writing an exact cover as a regression)** Let $S_1, \dots, S_m$ and $q$ be an input to [EXACT-COVER](#def-exact-cover). Let $\mathbf{X}$ be the matrix with $3q$ rows and $m$ columns whose entry in row $i$ and column $j$ is 1 if $i \in S_j$ and 0 if not, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ be the vector of $3q$ ones.
>
> Show that some $q$ of the sets form an exact cover if and only if some $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\in \mathbb{R}^m$ with at most $q$ nonzero entries has $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$.

> **NOTE:**
>
> *Solution 2*. **From a cover to a regression.** Suppose that $q$ of the sets hold every integer from 1 to $3q$ exactly once. Let $b_j = 1$ for these sets and $b_j = 0$ for the others, so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ has $q$ nonzero entries. Entry $i$ of $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ counts the chosen sets that hold $i$, which is 1. So $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$.
>
> **From a regression to a cover.** Suppose that $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ for some $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ with at most $q$ nonzero entries. Call $S_j$ a chosen set if $b_j \ne 0$. Row $i$ of $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ says
>
> $$\sum_{j \,:\, i \in S_j} b_j = 1.
> \tag{5}$$
>
> A sum of zeros is not 1, so $b_j \ne 0$ for some $S_j$ that holds $i$. So the chosen sets together hold all $3q$ integers. There are at most $q$ of them, with three integers each, so they have at most $3q$ places for $3q$ integers. That leaves no place for a repeat: there are exactly $q$ chosen sets, and each integer is in exactly one of them.

> **NOTE:**
>
> **Theorem 3 (Sparse regression is NP-hard)** [SPARSE-REGRESSION](#def-sparse-regression) is [NP-hard](reductions.llms.md#def-np-complete) ([Natarajan 1995](#ref-natarajan1995sparse)). In particular, [EXACT-COVER](#def-exact-cover) [reduces in polynomial time](reductions.llms.md#def-reduction) to SPARSE-REGRESSION:
>
> $$\text{EXACT-COVER} \le_p \text{SPARSE-REGRESSION}.
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Map the sets $S_1, \dots, S_m$ and $q$ to the matrix $\mathbf{X}$ whose entry in row $i$ and column $j$ is 1 if $i \in S_j$ and 0 if not, and to the vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ of $3q$ ones, with $k = q$ and $\epsilon = 0$. The matrix has $3qm$ entries, so the map takes [polynomial time](p-and-np.llms.md#def-runs-in-time). With $\epsilon = 0$, the distance condition says that $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. The solution to [Exercise 2](#exr-sparse-regression-hard) shows that the two answers agree, so the map is a [reduction](reductions.llms.md#def-reduction).
>
> [EXACT-COVER](#def-exact-cover) is [NP-complete](#thm-exact-cover-np-complete), so every problem in [NP](p-and-np.llms.md#def-class-np) [reduces](reductions.llms.md#def-reduction) to it. Since [reductions can be chained](reductions.llms.md#thm-reduction-transitive), every problem in NP also reduces to [SPARSE-REGRESSION](#def-sparse-regression).

> **NOTE:**
>
> **Example 4 (Finding the two teams by regression)** The [reduction](reductions.llms.md#def-reduction) in [Theorem 3](#thm-sparse-regression-hard) turns the [four teams](#exm-exact-cover) into a regression with the matrix in [Figure 2](#fig-exact-cover), six ones to fit, $k = 2$, and $\epsilon = 0$. The best fit for each pair of columns is:
>
> Show code
>
> ``` downlit
> team_pairs <- utils::combn(4, 2)
> pair_distance <- apply(team_pairs, 2, function(pair) {
>   fit <- stats::lm.fit(teams_matrix[, pair], rep(1, 6))
>   sqrt(sum(fit$residuals^2))
> })
> team_fits <- tibble::tibble(
>   pair = paste(team_pairs[1, ], "and", team_pairs[2, ]),
>   distance = round(pair_distance, 3)
> )
> team_fits
> ```
>
> Show code
>
> ``` downlit
> ggplot2::ggplot(team_fits, ggplot2::aes(x = distance, y = pair)) +
>   ggplot2::geom_col(fill = "gray80", width = 0.6) +
>   ggplot2::geom_text(ggplot2::aes(label = distance), hjust = -0.2) +
>   ggplot2::scale_x_continuous(
>     expand = ggplot2::expansion(mult = c(0.02, 0.15))
>   ) +
>   ggplot2::labs(x = "Distance from the six ones", y = "Pair of teams")
> ```
>
> [![Six horizontal bars, one for each pair of teams. The bar for teams 1 and 3 has length 0, and the others are longer than 0.5.](hard-fitting-problems_files/figure-html/fig-team-regression-1.png)](hard-fitting-problems_files/figure-html/fig-team-regression-1.png "Figure 3: The distance between the best fit and the six ones, for each pair of teams. Only teams 1 and 3 reach a distance of 0.")
>
> Figure 3: The distance between the best fit and the six ones, for each pair of teams. Only teams 1 and 3 reach a distance of 0.
>
> In [Figure 3](#fig-team-regression) only the pair of teams 1 and 3 has a distance of 0. That pair is the [exact cover](#def-exact-cover).

> **NOTE:**
>
> *Remark 1* (Best-subset selection is a hard search). Best-subset selection looks for the regression with the fewest nonzero coefficients that fits the data to a given tolerance. An algorithm that finds a sparsest $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ would [decide](models-of-computation.llms.md#def-tm-computes) [SPARSE-REGRESSION](#def-sparse-regression), by checking whether that $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ has at most $k$ nonzero entries. If such an algorithm ran in [polynomial time](p-and-np.llms.md#def-runs-in-time), a [theorem about NP-hard problems](reductions.llms.md#thm-np-complete-in-p) would put every problem in NP into P, and since [P is contained in NP](p-and-np.llms.md#thm-p-subset-np), P would equal NP. This hardness is one reason practical methods use greedy forward selection or replace the count of nonzero coefficients with a convex penalty, as the lasso does.

# 4 Clustering

> **NOTE:**
>
> *Remark 2* (k-means clustering is NP-hard). A k-means clustering splits data points into a given number of groups, called clusters, so that the points in each cluster lie close to the mean of that cluster. The decision version of the k-means clustering problem asks: given points $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}_n$, a number of clusters and a bound, can the points be split into that many clusters so that the sum of the squared distances from each point to the mean of its cluster is at most the bound? Aloise et al. ([2009](#ref-aloise2009np)) showed that this [decision problem](p-and-np.llms.md#def-decision-problem) is [NP-hard](reductions.llms.md#def-np-complete) even for two clusters, when the dimension of the points is part of the input. Mahajan et al. ([2009](#ref-mahajan2009planar)) showed that it stays NP-hard for points in the plane, when the number of clusters is part of the input. As with sparse regression in [Remark 1](#rem-best-subset-hard), an algorithm that finds the best clusters in [polynomial time](p-and-np.llms.md#def-runs-in-time) would [decide](models-of-computation.llms.md#def-tm-computes) this problem by checking whether the cost of those clusters is at most the bound, so a [theorem about NP-hard problems](reductions.llms.md#thm-np-complete-in-p) would put every problem in NP into P, and the [theorem](p-and-np.llms.md#thm-p-subset-np) that P is contained in NP would then make P equal NP. This hardness is one reason the methods used in practice are local searches, which can stop at clusters that are not the best.

# 5 Training a small neural network

> **NOTE:**
>
> **Definition 3 (Linear threshold function)** A [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $h : \mathbb{R}^D \to \mathopen{}\left\{0, 1\right\}\mathclose{}$ is a **linear threshold function** if there are a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of weights $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\in \mathbb{R}^D$ and a threshold $\tau \in \mathbb{R}$ with
>
> $$h(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \begin{cases}
> 1 & \text{if } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}} \cdot \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}} \ge \tau, \\
> 0 & \text{otherwise}
> \end{cases}
> \tag{7}$$
>
> ([Blum and Rivest 1992](#ref-blum1992training)).

> **NOTE:**
>
> **Example 5 (The OR of two bits)** Let $x_1$ and $x_2$ be two bits. Their OR is $1$ when at least one of them is $1$. Take the weights $1$ and $1$ and the threshold $\frac{1}{2}$ in the definition of a [linear threshold function](#def-linear-threshold-function):
>
> $$h(x_1, x_2) = \begin{cases}
> 1 & \text{if } x_1 + x_2 \ge \frac{1}{2}, \\
> 0 & \text{otherwise.}
> \end{cases}
> \tag{8}$$
>
> The sum $x_1 + x_2$ is $0$ at the input $(0, 0)$, and it is $1$ or $2$ at the other three inputs. So $h$ is the OR of the two bits. [Figure 4](#fig-or-threshold) shows that a line separates $(0, 0)$ from the other inputs.
>
> Show code
>
> ``` downlit
> bit <- 0:1
> or_inputs <- tidyr::expand_grid(x_1 = bit, x_2 = bit) |>
>   dplyr::mutate(output = factor(pmax(x_1, x_2)))
>
> ggplot2::ggplot(or_inputs, ggplot2::aes(x = x_1, y = x_2)) +
>   ggplot2::geom_abline(intercept = 1 / 2, slope = -1) +
>   ggplot2::geom_point(
>     ggplot2::aes(shape = output, color = output),
>     size = 4,
>     stroke = 1.2
>   ) +
>   ggplot2::scale_shape_manual(values = c("0" = 1, "1" = 16)) +
>   ggplot2::scale_color_manual(
>     values = c("0" = "#D55E00", "1" = "#0072B2")
>   ) +
>   ggplot2::scale_x_continuous(breaks = bit) + # check-unexplained-choices: allow
>   ggplot2::scale_y_continuous(breaks = bit) + # check-unexplained-choices: allow
>   ggplot2::coord_equal(xlim = c(-0.3, 1.3), ylim = c(-0.3, 1.3)) +
>   ggplot2::labs(
>     x = quote("first bit," ~ x[1]),
>     y = quote("second bit," ~ x[2])
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Four points at the corners of a square. The corner (0, 0) is an open circle, for the value 0. The other three corners are filled circles, for the value 1. A falling line cuts the corner (0, 0) off from the other three.](hard-fitting-problems_files/figure-html/fig-or-threshold-1.png)](hard-fitting-problems_files/figure-html/fig-or-threshold-1.png "Figure 4: The OR of two bits at each of the four inputs. The line is x_1 + x_2 = \frac{1}{2}.")
>
> Figure 4: The OR of two bits at each of the four inputs. The line is $x_1 + x_2 = \frac{1}{2}$.

> **NOTE:**
>
> **Exercise 3 (The exclusive or and linear threshold functions)** Two bits $x_1$ and $x_2$ have exclusive or $1$ when exactly one of them is $1$, and exclusive or $0$ otherwise.
>
> Show that no [linear threshold function](#def-linear-threshold-function) equals their exclusive or at all four inputs.

> **NOTE:**
>
> *Solution 3*. Suppose that weights $\beta_1$ and $\beta_2$ and a threshold $\tau$ give the exclusive or. By [Equation 7](#eq-linear-threshold-function), each input needs an inequality:
>
> - the input $(0, 0)$ has output $0$, which needs $0 < \tau$;
> - the input $(1, 0)$ has output $1$, which needs $\beta_1 \ge \tau$;
> - the input $(0, 1)$ has output $1$, which needs $\beta_2 \ge \tau$;
> - the input $(1, 1)$ has output $0$, which needs $\beta_1 + \beta_2 < \tau$.
>
> Add the second and the third:
>
> $$\begin{aligned}
> \beta_1 + \beta_2
> &\ge 2 \tau
> && \text{(add)} \\
> &> \tau
> && \text{(since } \tau > 0 \text{)}
> \end{aligned}
> \tag{9}$$
>
> This contradicts the fourth. So no weights and threshold give the exclusive or.

> **NOTE:**
>
> **Theorem 4 (No linear threshold function equals the exclusive or)** Let $g(x_1, x_2)$ be the exclusive or of the bits $x_1$ and $x_2$. Every [linear threshold function](#def-linear-threshold-function) $h : \mathbb{R}^2 \to \mathopen{}\left\{0, 1\right\}\mathclose{}$ differs from $g$ at one or more of the four inputs:
>
> $$h(x_1, x_2) \ne g(x_1, x_2)
> \quad \text{for some } x_1, x_2 \in \mathopen{}\left\{0, 1\right\}\mathclose{}.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. By the solution to [Exercise 3](#exr-xor-threshold).

> **NOTE:**
>
> **Definition 4 (Three-node network)** Let $h_1, h_2 : \mathbb{R}^D \to \mathopen{}\left\{0, 1\right\}\mathclose{}$ and $h_3 : \mathbb{R}^2 \to \mathopen{}\left\{0, 1\right\}\mathclose{}$ be [linear threshold functions](#def-linear-threshold-function). The **three-node network** with nodes $h_1$, $h_2$, and $h_3$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function)
>
> $$f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = h_3\mathopen{}\left(h_1(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}), h_2(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}})\right)\mathclose{}
> \tag{11}$$
>
> ([Blum and Rivest 1992](#ref-blum1992training)).

> **NOTE:**
>
> **Example 6 (A three-node network for the exclusive or)** Let $f$ be the exclusive or of two bits $x_1$ and $x_2$: $f = 1$ if $x_1 \ne x_2$, and $f = 0$ if $x_1 = x_2$. [No linear threshold function gives it](#thm-xor-threshold). A [three-node network](#def-three-node-network) does. Let its three nodes be such that
>
> - $h_1(x_1, x_2) = 1$ if $x_1 + x_2 \ge \frac{1}{2}$,
> - $h_2(x_1, x_2) = 1$ if $-x_1 - x_2 \ge -\frac{3}{2}$,
> - $h_3(u_1, u_2) = 1$ if $u_1 + u_2 \ge 2$.
>
> The node $h_1$ says that at least one bit is $1$, and $h_2$ says that at most one bit is $1$. The node $h_3$ says that both statements hold. [Table 1](#tbl-three-node-xor) lists the values.
>
> | $x_1$ | $x_2$ | $h_1$ | $h_2$ | $f$ |
> |:-----:|:-----:|:-----:|:-----:|:---:|
> |   0   |   0   |   0   |   1   |  0  |
> |   0   |   1   |   1   |   1   |  1  |
> |   1   |   0   |   1   |   1   |  1  |
> |   1   |   1   |   1   |   0   |  0  |
>
> Table 1: The values of the [three-node network](#def-three-node-network) at the four inputs
>
> In [Figure 5](#fig-three-node-xor), the output is $1$ on the band between two lines, one for each of $h_1$ and $h_2$.
>
> Show code
>
> ``` downlit
> bit <- 0:1
> xor_inputs <- tidyr::expand_grid(x_1 = bit, x_2 = bit) |>
>   dplyr::mutate(output = factor((x_1 + x_2) %% 2))
> band <- tibble::tibble(
>   x_1 = c(-1, 2),
>   lower = 1 / 2 - x_1,
>   upper = 3 / 2 - x_1
> )
>
> ggplot2::ggplot(xor_inputs, ggplot2::aes(x = x_1)) +
>   ggplot2::geom_ribbon(
>     data = band,
>     ggplot2::aes(ymin = lower, ymax = upper),
>     fill = "#0072B2",
>     alpha = 0.15
>   ) +
>   ggplot2::geom_abline(intercept = c(1 / 2, 3 / 2), slope = -1) +
>   ggplot2::geom_point(
>     ggplot2::aes(y = x_2, shape = output, color = output),
>     size = 4,
>     stroke = 1.2
>   ) +
>   ggplot2::scale_shape_manual(values = c("0" = 1, "1" = 16)) +
>   ggplot2::scale_color_manual(
>     values = c("0" = "#D55E00", "1" = "#0072B2")
>   ) +
>   ggplot2::scale_x_continuous(breaks = bit) + # check-unexplained-choices: allow
>   ggplot2::scale_y_continuous(breaks = bit) + # check-unexplained-choices: allow
>   ggplot2::coord_equal(xlim = c(-0.3, 1.3), ylim = c(-0.3, 1.3)) +
>   ggplot2::labs(
>     x = quote("first bit," ~ x[1]),
>     y = quote("second bit," ~ x[2])
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Four points at the corners of a square. The corners (0, 0) and (1, 1) are open circles, for the value 0. The corners (0, 1) and (1, 0) are filled circles, for the value 1. Two parallel falling lines bound a shaded band. The two filled circles are inside the band, and the two open circles are outside it.](hard-fitting-problems_files/figure-html/fig-three-node-xor-1.png)](hard-fitting-problems_files/figure-html/fig-three-node-xor-1.png "Figure 5: The exclusive or of two bits at each of the four inputs. The lines are x_1 + x_2 = \frac{1}{2} and x_1 + x_2 = \frac{3}{2}. The network gives 1 on the shaded band.")
>
> Figure 5: The exclusive or of two bits at each of the four inputs. The lines are $x_1 + x_2 = \frac{1}{2}$ and $x_1 + x_2 = \frac{3}{2}$. The network gives $1$ on the shaded band.

> **NOTE:**
>
> *Remark 3* (Training a three-node network is NP-complete). Training a network means finding weights and thresholds that fit given examples. Its decision version for a [three-node network](#def-three-node-network) asks: given inputs in $\mathopen{}\left\{0, 1\right\}\mathclose{}^D$ and a wanted output of $0$ or $1$ for each, is there a three-node network that gives every wanted output? Blum and Rivest ([1992](#ref-blum1992training)) showed that this [decision problem](p-and-np.llms.md#def-decision-problem) is [NP-complete](reductions.llms.md#def-np-complete). For one [linear threshold function](#def-linear-threshold-function) in place of the network, linear programming answers the same question in [polynomial time](p-and-np.llms.md#def-runs-in-time) ([Blum and Rivest 1992](#ref-blum1992training)).
>
> The result is about fitting every example exactly, with nodes that jump from $0$ to $1$. It does not say that every set of examples is hard to fit.

# Further reading

> **NOTE:**
>
> - Garey and Johnson ([1979](#ref-garey1979computers)): a catalog of [NP-complete](reductions.llms.md#def-np-complete) problems, which includes [exact cover by 3-sets](#def-exact-cover).

# References

Aloise, Daniel, Amit Deshpande, Pierre Hansen, and Preyas Popat. 2009. “NP-Hardness of Euclidean Sum-of-Squares Clustering.” *Machine Learning* 75 (2): 245–48. <https://doi.org/10.1007/s10994-009-5103-0>.

Blum, Avrim L., and Ronald L. Rivest. 1992. “Training a 3-Node Neural Network Is NP-Complete.” *Neural Networks* 5 (1): 117–27. <https://doi.org/10.1016/S0893-6080(05)80010-3>.

Garey, Michael R., and David S. Johnson. 1979. *Computers and Intractability: A Guide to the Theory of NP-Completeness*. W. H. Freeman.

Henderson, Harold V., and Paul F. Velleman. 1981. “Building Multiple Regression Models Interactively.” *Biometrics* 37 (2): 391–411. <https://doi.org/10.2307/2530428>.

Mahajan, Meena, Prajakta Nimbhorkar, and Kasturi Varadarajan. 2009. “The Planar $k$-Means Problem Is NP-Hard.” *WALCOM: Algorithms and Computation*, Lecture notes in computer science, vol. 5431: 274–85. <https://doi.org/10.1007/978-3-642-00202-1_24>.

Natarajan, B. K. 1995. “Sparse Approximate Solutions to Linear Systems.” *SIAM Journal on Computing* 24 (2): 227–34. <https://doi.org/10.1137/S0097539792240406>.

Wikipedia contributors. 2026. *Exact Cover — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Exact_cover>.

Back to top
