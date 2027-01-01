# Sketched least squares

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2027-01-01 11:07:14 (PST)

[Solving a least squares problem](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) by the [normal equations](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-normal-equations) takes [time proportional to the number of observations](matrix-operations.llms.md#exm-least-squares-cost) and to the square of the number of coefficients. When there are many observations, a [sparse embedding matrix](#def-sparse-embedding) can first compress them at random to a much smaller number of rows. With a high [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), the [solution of the compressed problem](#def-sketched-least-squares) [fits the full data almost as well as the best coefficients do](#cor-sketched-least-squares).

# 1 Compressing rows at random

> **NOTE:**
>
> **Definition 1 (Sparse embedding matrix)** Let $m$ and $n$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). For each $i \in {\mathopen{}\left\{1, \dots, n\right\}\mathclose{}}$, draw a row number $h(i)$ [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{1, \dots, m\right\}\mathclose{}}$ and a sign $\sigma_i$ uniformly from ${\mathopen{}\left\{-1, 1\right\}\mathclose{}}$, all $2n$ draws [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). The $m \times n$ **sparse embedding matrix** is the random matrix $\mathbf{S}$ whose column $i$ has the sign $\sigma_i$ in row $h(i)$ and $0$ in every other row:
>
> $$S_{ki} \stackrel{\text{def}}{=}\sigma_i \, {\mathbb{1}\mathopen{}\left(h(i) = k\right)\mathclose{}}
> \tag{1}$$
>
> (adapted from [Woodruff 2014, sec. 2.1](#ref-woodruff2014sketching)).

> **NOTE:**
>
> **Example 1 (A sparse embedding matrix adds signed rows)** [Figure 1](#fig-sparse-embedding) shows one draw of a [sparse embedding matrix](#def-sparse-embedding) with $m = 3$ rows and $n = 6$ columns. Multiplying it by a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\in \mathbb{R}^6$ adds up the entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ in $3$ groups, with a sign on each entry:
>
> $$\mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}=
> \begin{pmatrix}
> v_4 - v_2 \\
> v_1 - v_5 + v_6 \\
> v_3
> \end{pmatrix}.
> \tag{2}$$
>
> For $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= {(3, 1, 4, 1, 5, 9)}^{\top}$, the product is ${(0, 7, 4)}^{\top}$.
>
> Show code
>
> ``` downlit
> cells <- expand.grid(row = 1:3, column = 1:6)
> cells$entry <- ifelse(
>   embedding_rows[cells$column] == cells$row,
>   embedding_signs[cells$column],
>   0
> )
>
> ggplot2::ggplot(cells, ggplot2::aes(column, row, fill = factor(entry))) +
>   ggplot2::geom_tile(color = "grey50") +
>   ggplot2::geom_text(ggplot2::aes(label = entry)) +
>   # one tick for each column and each row
>   ggplot2::scale_x_continuous(
>     breaks = 1:6, # check-unexplained-choices: allow
>     position = "top"
>   ) +
>   ggplot2::scale_y_reverse(
>     breaks = 1:3 # check-unexplained-choices: allow
>   ) +
>   ggplot2::scale_fill_manual(
>     values = c("-1" = "#E69F00", "0" = "white", "1" = "#56B4E9"),
>     guide = "none"
>   ) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(x = "column i", y = "row k") +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(panel.grid = ggplot2::element_blank())
> ```
>
> [![Grid of 3 rows and 6 columns. Row 1 has -1 in column 2 and 1 in column 4. Row 2 has 1 in column 1, -1 in column 5, and 1 in column 6. Row 3 has 1 in column 3. Every other cell is 0.](sketched-least-squares_files/figure-html/fig-sparse-embedding-1.png)](sketched-least-squares_files/figure-html/fig-sparse-embedding-1.png "Figure 1: One draw of a sparse embedding matrix with 3 rows and 6 columns. Each column has one entry that is not 0.")
>
> Figure 1: One draw of a sparse embedding matrix with 3 rows and 6 columns. Each column has one entry that is not 0.

> **NOTE:**
>
> **Example 2 (Compressing a matrix takes at most two operations per entry)** Let $\mathbf{S}$ be an $m \times n$ [sparse embedding matrix](#def-sparse-embedding), and let $\mathbf{A}$ be an $n \times d$ matrix. To compute $\mathbf{S} \mathbf{A}$, start with an $m \times d$ matrix of zeros. For each row $i$ of $\mathbf{A}$, multiply the row by the sign $\sigma_i$, and add the result to row $h(i)$ of the new matrix. Each of the $nd$ entries of $\mathbf{A}$ takes one multiplication and one addition, so the product takes at most $2nd$ operations, which is ${O\mathopen{}\left(nd\right)\mathclose{}}$.
>
> [Computing the same product by inner products](matrix-operations.llms.md#exm-matrix-product-cost) takes $m d (2n - 1)$ operations, which grows with $m$ too. The sparse product costs less, because $\mathbf{S}$ has only $n$ entries that are not $0$.

# 2 Keeping lengths

> **NOTE:**
>
> **Definition 2 (Subspace embedding)** Let $V$ be a [subspace](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-subspace) of $\mathbb{R}^n$, and let $\varepsilon\in (0, 1)$. An $m \times n$ matrix $\mathbf{S}$ is an $\varepsilon$-embedding of $V$ if multiplying by $\mathbf{S}$ changes the square of the [length](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-euclidean-norm) of each [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) in $V$ by at most the fraction $\varepsilon$:
>
> $${\mathopen{}\left\lVert\mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2 \in
> \mathopen{}\left[(1 - \varepsilon) {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2, \; (1 + \varepsilon) {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2\right]\mathclose{}
> \quad \text{for every } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\in V
> \tag{3}$$
>
> (adapted from [Woodruff 2014](#ref-woodruff2014sketching), definition 1).

> **NOTE:**
>
> **Example 3 (One random matrix nearly keeps every length in a plane)** The function `sparse_embed()` draws the entries of a [sparse embedding matrix](#def-sparse-embedding) and multiplies it by a matrix without storing the zeros. The last line compresses a matrix of two columns to 4 rows. Its first column is all ones, and its second has the log weights of the diamonds in the `diamonds` data of the R package ggplot2.
>
> Show code
>
> ``` downlit
> carat <- log(ggplot2::diamonds$carat)
> price <- log(ggplot2::diamonds$price)
> n_diamonds <- length(price)
>
> # Multiply a random sparse embedding matrix with m rows by the matrix a
> sparse_embed <- function(a, m) {
>   row <- sample(m, nrow(a), replace = TRUE)
>   sign <- sample(c(-1, 1), nrow(a), replace = TRUE)
>   rowsum(sign * a, factor(row, levels = seq_len(m)))
> }
>
> set.seed(200)
> sparse_embed(cbind(1, carat), 4)
> #>             carat
> #> 1   15   81.19783
> #> 2   27 -206.34889
> #> 3   -1  -24.10441
> #> 4 -113  -35.97560
> ```
>
> Take the plane $V$ in $\mathbb{R}^n$ that contains the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of ones and the vector of log weights of the $n = 53,940$ diamonds. Every vector in $V$ is a multiple of $\cos(\theta) \, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_1 + \sin(\theta) \, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_2$ for some angle $\theta$, where $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_1$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_2$ form an [orthonormal basis](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-orthonormal-basis) of $V$. A multiple does not change the ratio ${\mathopen{}\left\lVert\mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2 / {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2$, so the ratios at all angles describe the whole plane.
>
> Show code
>
> ``` downlit
> set.seed(201)
> plane_basis <- qr.Q(qr(cbind(1, carat)))
> compressed <- sparse_embed(plane_basis, 500)
> angles <- seq(0, 180, length.out = 361)
> directions <- rbind(cos(angles * pi / 180), sin(angles * pi / 180))
> ratios <- colSums((compressed %*% directions)^2)
> stopifnot(abs(ratios - 1) < 0.1)
>
> ggplot2::ggplot(
>   tibble::tibble(angle = angles, ratio = ratios),
>   ggplot2::aes(angle, ratio)
> ) +
>   ggplot2::geom_hline(yintercept = range(ratios), linetype = "dashed") +
>   ggplot2::geom_line() +
>   # eighths of a turn
>   ggplot2::scale_x_continuous(
>     breaks = seq(0, 180, by = 45) # check-unexplained-choices: allow
>   ) +
>   ggplot2::labs(
>     x = "angle in the plane (degrees)",
>     y = "ratio of squared lengths"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![A smooth wave over angles from 0 to 180 degrees. It has one highest point and one lowest point, which touch two dashed horizontal lines, both within 0.1 of 1.](sketched-least-squares_files/figure-html/fig-subspace-embedding-1.png)](sketched-least-squares_files/figure-html/fig-subspace-embedding-1.png "Figure 2: Ratio of the squared length after compression to the squared length before, for each direction in the plane, with one random sparse embedding matrix of 500 rows. The dashed lines are the smallest and the largest ratio.")
>
> Figure 2: Ratio of the squared length after compression to the squared length before, for each direction in the plane, with one random sparse embedding matrix of 500 rows. The dashed lines are the smallest and the largest ratio.
>
> In [Figure 2](#fig-subspace-embedding), every ratio is between 0.923 and 1.039. The largest difference between a ratio and $1$ is about 0.077, so this matrix is an $\varepsilon$-embedding of the plane for each $\varepsilon< 1$ that is at least that difference. It has only 500 rows, fewer than one for every 100 diamonds.

> **NOTE:**
>
> **Theorem 1 (A sparse embedding matrix with enough rows keeps the lengths in a subspace)** Let $V$ be a [subspace](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-subspace) of $\mathbb{R}^n$ with [dimension](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-dimension) $d \ge 1$, let $\varepsilon\in (0, 1)$, and let $\mathbf{S}$ be an $m \times n$ [sparse embedding matrix](#def-sparse-embedding). The matrix fails to be an $\varepsilon$-embedding of $V$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $2 d^2 / (m \varepsilon^2)$:
>
> $${\Pr\mathopen{}\left(\mathbf{S} \text{ is an } \varepsilon\text{-embedding of } V\right)\mathclose{}} \ge 1 - \frac{2 d^2}{m \varepsilon^2}.
> \tag{4}$$
>
> The number of rows that this bound asks for depends on $d$ and not on $n$ (adapted from [Nelson and Nguyen 2013](#ref-nelson2013osnap), theorem 3).

> **NOTE:**
>
> *Proof*. Let $\mathbf{U}$ be an $n \times d$ matrix whose columns are an [orthonormal basis](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-orthonormal-basis) of $V$, and let ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_i}^{\top}$ be its row $i$. Let $\mathbf{E}$ be the $d \times d$ matrix
>
> $$\mathbf{E} \stackrel{\text{def}}{=}{(\mathbf{S} \mathbf{U})}^{\top} (\mathbf{S} \mathbf{U}) - \mathbb{I}.
> \tag{5}$$
>
> *A small error matrix is enough.* Take a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) in $V$, and write it as $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathbf{U} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\in \mathbb{R}^d$. The columns of $\mathbf{U}$ are [orthonormal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthonormal-vectors), so $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ have the same length. The change in the squared length is
>
> $$\begin{aligned}
> {\mathopen{}\left\lVert\mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2 - {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{\top} {(\mathbf{S} \mathbf{U})}^{\top} (\mathbf{S} \mathbf{U}) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} - {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} &&\text{since } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}= \mathbf{U} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\\
> &= {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{\top} \mathbf{E} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}} &&\text{by the definition of } \mathbf{E}.
> \end{aligned}
> \tag{6}$$
>
> The [Cauchy–Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz) bounds it twice, first for the vectors $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ and $\mathbf{E} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$, and then for $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$ and each row of $\mathbf{E}$:
>
> $$\begin{aligned}
> \mathopen{}\left|{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}}^{\top} \mathbf{E} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right|\mathclose{}
> &\le \mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right\rVert\mathclose{} \mathopen{}\left\lVert\mathbf{E} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right\rVert\mathclose{} \\
> &\le {{\mathopen{}\left\lVert\mathbf{E}\right\rVert\mathclose{}}_{\mathrm{F}}} {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\right\rVert\mathclose{}}^2,
> \end{aligned}
> \tag{7}$$
>
> where ${{\mathopen{}\left\lVert\mathbf{E}\right\rVert\mathclose{}}_{\mathrm{F}}}$ is the [Frobenius norm](https://morrison-lab.github.io/lads/linear-algebra-trace.html#def-frobenius-norm). So $\mathbf{S}$ is an $\varepsilon$-embedding of $V$ whenever ${{\mathopen{}\left\lVert\mathbf{E}\right\rVert\mathclose{}}_{\mathrm{F}}} \le \varepsilon$.
>
> *The error matrix is a sum over pairs of rows.* Row $k$ of $\mathbf{S} \mathbf{U}$ adds up the rows $i$ of $\mathbf{U}$ with $h(i) = k$, each multiplied by its sign $\sigma_i$. So ${(\mathbf{S} \mathbf{U})}^{\top} (\mathbf{S} \mathbf{U})$ is a sum over pairs of rows of $\mathbf{U}$ with the same value of $h$. The sign of a row paired with itself is squared, so those terms add up to ${\mathbf{U}}^{\top} \mathbf{U}$, which is the identity matrix. The pairs of different rows are left. Their sum is $\mathbf{E}$:
>
> $$\mathbf{E} = \sum_{i < j} \sigma_i \sigma_j \, {\mathbb{1}\mathopen{}\left(h(i) = h(j)\right)\mathclose{}} \, \mathbf{G}_{ij},
> \qquad
> \mathbf{G}_{ij} \stackrel{\text{def}}{=}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_i {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j}^{\top} + \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_i}^{\top}.
> \tag{8}$$
>
> *The mean of its squared norm is small.* Expand ${{\mathopen{}\left\lVert\mathbf{E}\right\rVert\mathclose{}}_{\mathrm{F}}^2}$ into products of two terms of this sum. For two different pairs, some row number occurs in only one of them, and its sign has mean $0$ and is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the rest, so the product has mean $0$. Only the squares of the terms remain. Two different rows of $\mathbf{U}$ go to the same row of $\mathbf{S} \mathbf{U}$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/m$:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[{{\mathopen{}\left\lVert\mathbf{E}\right\rVert\mathclose{}}_{\mathrm{F}}^2}\right]\mathclose{}}
> &= \frac{1}{m} \sum_{i < j} {{\mathopen{}\left\lVert\mathbf{G}_{ij}\right\rVert\mathclose{}}_{\mathrm{F}}^2} &&\text{by the last two facts} \\
> &\le \frac{1}{m} \sum_{i < j} 4 {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_i\right\rVert\mathclose{}}^2 {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j\right\rVert\mathclose{}}^2 &&\text{by the Cauchy--Schwarz inequality} \\
> &\le \frac{2}{m} \mathopen{}\left(\sum_{i=1}^n {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_i\right\rVert\mathclose{}}^2\right)\mathclose{}^2 &&\text{since the square has each pair twice} \\
> &= \frac{2 d^2}{m} &&\text{since the } d \text{ columns of } \mathbf{U} \text{ have length } 1.
> \end{aligned}
> \tag{9}$$
>
> The second row uses ${{\mathopen{}\left\lVert\mathbf{G}_{ij}\right\rVert\mathclose{}}_{\mathrm{F}}^2} = 2 {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_i\right\rVert\mathclose{}}^2 {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j\right\rVert\mathclose{}}^2 + 2 \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_i}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}_j\right)\mathclose{}^2$.
>
> *A large error is rare.* [Markov’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-markov) gives
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left({{\mathopen{}\left\lVert\mathbf{E}\right\rVert\mathclose{}}_{\mathrm{F}}^2} \ge \varepsilon^2\right)\mathclose{}}
> &\le \frac{{\mathbb{E}\mathopen{}\left[{{\mathopen{}\left\lVert\mathbf{E}\right\rVert\mathclose{}}_{\mathrm{F}}^2}\right]\mathclose{}}}{\varepsilon^2} \\
> &\le \frac{2 d^2}{m \varepsilon^2}.
> \end{aligned}
> \tag{10}$$
>
> When this [event](https://morrison-lab.github.io/pds/probability-basics.html#def-event) does not occur, the Frobenius norm of $\mathbf{E}$ is less than $\varepsilon$, and $\mathbf{S}$ is an $\varepsilon$-embedding of $V$.

> **NOTE:**
>
> **Example 4 (More rows keep the lengths closer)** Let $V$ be the [subspace](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-subspace) of all [linear combinations](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-linear-combination) of the [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) of ones, the log weights, and the log prices of the [diamonds](#exm-subspace-embedding). It has [dimension](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-dimension) $d = 3$. [Figure 3](#fig-sparse-embedding-rows) draws 100 [sparse embedding matrices](#def-sparse-embedding) for each of six values of $m$, and shows the smallest and the largest ratio ${\mathopen{}\left\lVert\mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2 / {\mathopen{}\left\lVert\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}\right\rVert\mathclose{}}^2$ over $V$ for each one. They are the smallest and the largest [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of ${(\mathbf{S} \mathbf{U})}^{\top} (\mathbf{S} \mathbf{U})$, where the columns of $\mathbf{U}$ are an [orthonormal basis](https://morrison-lab.github.io/lads/linear-algebra-orthonormal-bases.html#def-orthonormal-basis) of $V$.
>
> Show code
>
> ``` downlit
> set.seed(202)
> basis <- qr.Q(qr(cbind(1, carat, price)))
> row_counts <- 100 * 2^(0:5)
> draws <- expand.grid(draw = 1:100, rows = row_counts)
> extremes <- vapply(draws$rows, function(m) {
>   gram <- crossprod(sparse_embed(basis, m))
>   range(eigen(gram, symmetric = TRUE)$values)
> }, numeric(2))
> points <- tibble::tibble(
>   rows = rep(draws$rows, 2),
>   ratio = c(extremes[1, ], extremes[2, ]),
>   end = rep(c("smallest", "largest"), each = nrow(draws))
> )
> widest <- range(points$ratio[points$rows == 100])
> narrowest <- points$ratio[points$rows == 3200]
> stopifnot(
>   abs(widest - c(0.55, 1.6)) < 0.02,
>   abs(narrowest - 1) < 0.1
> )
> half_embedding <- extremes[1, ] >= 0.5 & extremes[2, ] <= 1.5
>
> ggplot2::ggplot(points, ggplot2::aes(rows, ratio, color = end)) +
>   ggplot2::geom_hline(yintercept = 1) +
>   ggplot2::geom_point(alpha = 0.3, size = 0.8) +
>   # one tick for each simulated number of rows
>   ggplot2::scale_x_log10(
>     breaks = row_counts # check-unexplained-choices: allow
>   ) +
>   ggplot2::scale_color_manual(
>     values = c(smallest = "#0072B2", largest = "#D55E00")
>   ) +
>   ggplot2::labs(
>     x = "number of rows m",
>     y = "ratio of squared lengths",
>     color = "ratio"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two groups of points above each of six numbers of rows, 100 to 3200. At 100 rows the smallest ratios go down to about 0.55, and the largest ratios go up to about 1.6. Both groups close in on a horizontal line at 1 as the rows increase, and at 3200 rows every point is within 0.1 of it.](sketched-least-squares_files/figure-html/fig-sparse-embedding-rows-1.png)](sketched-least-squares_files/figure-html/fig-sparse-embedding-rows-1.png "Figure 3: Smallest ratio (blue) and largest ratio (orange) of squared lengths over a subspace of dimension 3, for 100 random matrices at each number of rows. The horizontal axis is logarithmic.")
>
> Figure 3: Smallest ratio (blue) and largest ratio (orange) of squared lengths over a subspace of dimension 3, for 100 random matrices at each number of rows. The horizontal axis is logarithmic.
>
> For $\varepsilon= 1/2$, the bound of [Theorem 1](#thm-sparse-embedding) on the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of failure is $2 \cdot 3^2 / (m / 4) = 72 / m$. It says that $m = 720$ rows fail with probability at most $1/10$. In the simulation, far fewer rows are enough: with $m = 100$, 99 of the 100 matrices are already $1/2$-embeddings of $V$. The bound has to hold for every subspace of dimension $3$, so it need not be close for this one.

> **NOTE:**
>
> *Remark 1* (Dense random matrices need fewer rows and cost more to apply). The bound in [Theorem 1](#thm-sparse-embedding) asks for a number of rows that grows like $d^2$. A matrix whose entries are all [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) Gaussian draws needs a number that grows only like $d$ ([Woodruff 2014](#ref-woodruff2014sketching), theorem 6). But none of its entries is $0$, so multiplying it by an $n \times d$ matrix takes about $2 m n d$ operations, and the [sparse product](#exm-sparse-embedding-cost) takes at most $2 n d$. The two can be combined: a sparse matrix first compresses the $n$ rows, and a denser one then compresses the result.

# 3 Least squares on fewer rows

> **NOTE:**
>
> **Definition 3 (Sketched least squares solution)** Let $\mathbf{X}$ be an $n \times D$ matrix, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$, and let $\mathbf{S}$ be an $m \times n$ matrix. A **sketched least squares solution** is a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}}$ that is a [least squares solution](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) for the $m$ rows of $\mathbf{S} \mathbf{X}$ and $\mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$:
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}} \in \arg \min_{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}\in \mathbb{R}^D} {\mathopen{}\left\lVert\mathbf{S} \mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathbf{S} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2
> \tag{11}$$
>
> (adapted from [Woodruff 2014, sec. 2.5](#ref-woodruff2014sketching)).

> **NOTE:**
>
> **Example 5 (Lines fitted to 50 compressed rows of the diamonds data)** Fit the log price of a diamond by a line in its log weight, with $n = 53,940$ diamonds and $D = 2$ coefficients. [Figure 4](#fig-sketched-least-squares) compares the line through all the rows with 20 [sketched least squares solutions](#def-sketched-least-squares), each from its own [sparse embedding matrix](#def-sparse-embedding) with $m = 50$ rows.
>
> Show code
>
> ``` downlit
> set.seed(203)
> full_data <- cbind(1, carat, price)
> fit_rows <- function(rows) qr.coef(qr(rows[, 1:2]), rows[, 3])
> full_fit <- fit_rows(full_data)
> sketched_fits <- replicate(20, fit_rows(sparse_embed(full_data, 50)))
> sketched_lines <- tibble::tibble(
>   intercept = sketched_fits[1, ],
>   slope = sketched_fits[2, ]
> )
> shown <- sample(n_diamonds, 2000)
>
> ggplot2::ggplot(
>   tibble::tibble(carat = carat[shown], price = price[shown]),
>   ggplot2::aes(carat, price)
> ) +
>   ggplot2::geom_point(alpha = 0.15, size = 0.6) +
>   ggplot2::geom_abline(
>     ggplot2::aes(intercept = intercept, slope = slope),
>     data = sketched_lines, color = "#D55E00", alpha = 0.5
>   ) +
>   ggplot2::geom_abline(intercept = full_fit[1], slope = full_fit[2]) +
>   ggplot2::labs(
>     x = "log weight (log carats)",
>     y = "log price (log dollars)"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Cloud of points that rises from the lower left to the upper right. Twenty orange lines and one black line run through its middle. The orange lines have slightly different slopes, and the black line lies among them.](sketched-least-squares_files/figure-html/fig-sketched-least-squares-1.png)](sketched-least-squares_files/figure-html/fig-sketched-least-squares-1.png "Figure 4: Log price against log weight for 2,000 of the diamonds, with the least squares line through all the diamonds (black) and 20 lines from sketched data with 50 rows (orange).")
>
> Figure 4: Log price against log weight for 2,000 of the diamonds, with the least squares line through all the diamonds (black) and 20 lines from sketched data with 50 rows (orange).
>
> The slope through all the rows is 1.676. Each of the 20 other lines uses fewer rows than one for every 1,000 diamonds, and their slopes are between 1.511 and 1.806.

> **NOTE:**
>
> **Theorem 2 (An embedding makes the sketched solution fit almost as well as the best one)** Let $\mathbf{X}$ be an $n \times D$ matrix, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$, and let $V$ be the [span](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-span) of the columns of $\mathbf{X}$ together with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. Let $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}$ be a [least squares solution](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) for $\mathbf{X}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. If $\mathbf{S}$ is an $\varepsilon$-embedding of $V$ for some $\varepsilon\in (0, 1)$, then every [sketched least squares solution](#def-sketched-least-squares) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}}$ has a residual sum of squares that is at most $(1 + \varepsilon) / (1 - \varepsilon)$ times the smallest possible one:
>
> $${\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2 \le \frac{1 + \varepsilon}{1 - \varepsilon} {\mathopen{}\left\lVert\mathbf{X}\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2
> \tag{12}$$
>
> (adapted from [Woodruff 2014, sec. 2.5](#ref-woodruff2014sketching)).

> **NOTE:**
>
> *Proof*. Both $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ and $\mathbf{X}\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ are in $V$, so [Equation 3](#eq-subspace-embedding) applies to each of the two [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector):
>
> $$\begin{aligned}
> (1 - \varepsilon) {\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2
> &\le {\mathopen{}\left\lVert\mathbf{S} (\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{}}^2 &&\text{by the embedding} \\
> &\le {\mathopen{}\left\lVert\mathbf{S} (\mathbf{X}\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}})\right\rVert\mathclose{}}^2 &&\text{since } \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}} \text{ minimizes the sketched sum} \\
> &\le (1 + \varepsilon) {\mathopen{}\left\lVert\mathbf{X}\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2 &&\text{by the embedding}.
> \end{aligned}
> \tag{13}$$
>
> The number $1 - \varepsilon$ is positive, and dividing by it gives [Equation 12](#eq-sketched-residual).

> **NOTE:**
>
> **Example 6 (Sketching gives a slightly larger residual sum of squares)** For the [diamonds line](#exm-sketched-least-squares), [Figure 5](#fig-sketched-residuals) draws 200 [sparse embedding matrices](#def-sparse-embedding) with $500$ rows. For each one, it finds the smallest $\varepsilon$ for which the matrix is an $\varepsilon$-embedding of $V$, and compares the two sides of [Equation 12](#eq-sketched-residual), each divided by the smallest residual sum of squares.
>
> Show code
>
> ``` downlit
> set.seed(204)
> # full_data comes from the figure of the 20 lines, earlier on this page
> # nolint start: object_usage_linter.
> residual_sum <- function(b) sum((full_data %*% c(b, -1))^2)
> # nolint end
> smallest_sum <- residual_sum(full_fit)
> # full_data times this matrix has orthonormal columns
> to_basis <- solve(chol(crossprod(full_data)))
> trials <- replicate(200, {
>   sketch <- sparse_embed(full_data, 500)
>   gram <- crossprod(sketch %*% to_basis)
>   lengths <- eigen(gram, symmetric = TRUE)$values
>   c(max(abs(lengths - 1)), residual_sum(fit_rows(sketch)) / smallest_sum)
> })
> residuals <- tibble::tibble(error = trials[1, ], multiple = trials[2, ])
> stopifnot(
>   residuals$multiple < 1.05,
>   round(range(residuals$error), 2) == c(0.03, 0.25),
>   residuals$multiple <= (1 + residuals$error) / (1 - residuals$error)
> )
>
> ggplot2::ggplot(residuals, ggplot2::aes(error, multiple)) +
>   ggplot2::geom_function(fun = function(e) (1 + e) / (1 - e)) +
>   ggplot2::geom_point(alpha = 0.4, size = 0.8) +
>   ggplot2::labs(
>     x = "embedding error",
>     y = "multiple of the smallest sum"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Points with embedding error from about 0.03 to about 0.25 lie in a flat band just above 1, and all of them are below 1.05. A curve above them rises from less than 1.1 on the left to more than 1.6 on the right.](sketched-least-squares_files/figure-html/fig-sketched-residuals-1.png)](sketched-least-squares_files/figure-html/fig-sketched-residuals-1.png "Figure 5: Residual sum of squares of the sketched line, as a multiple of the smallest possible one, for 200 random matrices with 500 rows (points), and the bound (1 + \varepsilon) / (1 - \varepsilon) (line). The vertical axis does not start at 0.")
>
> Figure 5: Residual sum of squares of the sketched line, as a multiple of the smallest possible one, for 200 random matrices with 500 rows (points), and the bound $(1 + \varepsilon) / (1 - \varepsilon)$ (line). The vertical axis does not start at 0.
>
> The largest multiple in [Figure 5](#fig-sketched-residuals) is 1.02, well below the bound for every matrix.

> **NOTE:**
>
> **Corollary 1 (Sketching to enough rows gives nearly the smallest residual sum of squares)** Let $\mathbf{X}$ be an $n \times D$ matrix, let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$, and let $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}$ be a [least squares solution](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) for them. Let $\varepsilon\in (0, 1)$ and $\delta \in (0, 1)$, and let $\mathbf{S}$ be a [sparse embedding matrix](#def-sparse-embedding) whose number of rows $m$ is at least $2 (D + 1)^2 / (\delta \varepsilon^2)$. With [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1 - \delta$, every [sketched least squares solution](#def-sketched-least-squares) $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}}$ satisfies
>
> $${\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}_{\mathbf{S}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2 \le \frac{1 + \varepsilon}{1 - \varepsilon} {\mathopen{}\left\lVert\mathbf{X}\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}}^2.
> \tag{14}$$
>
> In words, such a solution has nearly the smallest residual sum of squares, and the number of rows that it needs does not depend on $n$.

> **NOTE:**
>
> *Proof*. The [span](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-span) $V$ of the $D$ columns of $\mathbf{X}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ has [dimension](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-dimension) $d \le D + 1$. If $d = 0$, both sides of [Equation 14](#eq-sketched-residual-random) are $0$. Otherwise, [Theorem 1](#thm-sparse-embedding) says that $\mathbf{S}$ fails to be an $\varepsilon$-embedding of $V$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most
>
> $$\begin{aligned}
> \frac{2 d^2}{m \varepsilon^2}
> &\le \frac{2 (D + 1)^2}{m \varepsilon^2} &&\text{since } d \le D + 1 \\
> &\le \delta &&\text{since } m \ge \frac{2 (D + 1)^2}{\delta \varepsilon^2}.
> \end{aligned}
> \tag{15}$$
>
> When $\mathbf{S}$ is such an embedding, [Theorem 2](#thm-sketched-least-squares) gives the inequality.

> **NOTE:**
>
> **Example 7 (Sketching takes fewer operations when there are many more observations than sketched rows)** Take $D = 20$ coefficients, $\varepsilon= 1/2$, and $\delta = 1/10$. [Corollary 1](#cor-sketched-least-squares) then asks for $2 \cdot 21^2 / (0.1 \cdot 0.25)$ rows, which is $m = 35,280$.
>
> [Forming the normal equations](matrix-operations.llms.md#exm-least-squares-cost) takes $D (D + 1) (2n - 1)$ operations for all $n$ rows. The compressed problem takes [at most](#exm-sparse-embedding-cost) $2 n (D + 1)$ operations to compress $\mathbf{X}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$, and then $D (D + 1) (2m - 1)$ to form its own normal equations. Both methods end with a system of $D$ equations, which costs the same for both and is left out here.
>
> Show code
>
> ``` downlit
> observations <- 10^seq(4, 7, length.out = 200)
> costs <- tibble::tibble(
>   n = rep(observations, 2),
>   operations = c(form_cost(observations), sketch_cost(observations)),
>   method = rep(c("all rows", "sketch"), each = 200)
> )
>
> ggplot2::ggplot(costs, ggplot2::aes(n, operations, linetype = method)) +
>   ggplot2::geom_line() +
>   ggplot2::scale_x_log10(labels = scales::label_comma()) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(
>     x = "number of observations n",
>     y = "number of operations"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![The solid line is straight and rises with slope 1. The dashed curve is flat on the left, crosses the solid line a little above 35,280 observations, and stays below it from there on. At ten million observations the dashed curve has turned upward and is more than ten times lower than the solid line.](sketched-least-squares_files/figure-html/fig-sketched-cost-1.png)](sketched-least-squares_files/figure-html/fig-sketched-cost-1.png "Figure 6: Operations before the last step of least squares with 20 coefficients, for all the rows (solid) and for a sketched problem with 35,280 rows (dashed). Both axes are logarithmic.")
>
> Figure 6: Operations before the last step of least squares with 20 coefficients, for all the rows (solid) and for a [sketched problem](#def-sketched-least-squares) with 35,280 rows (dashed). Both axes are logarithmic.
>
> In [Figure 6](#fig-sketched-cost), the [sketched problem](#def-sketched-least-squares) costs less once $n$ is a little larger than $m$. With ten million observations it takes about 19 times fewer operations. As $n$ grows with the other numbers fixed, the ratio of the two counts approaches $D$.

> **NOTE:**
>
> *Remark 2* (The guarantee is about the fit and not about the coefficients). [Corollary 1](#cor-sketched-least-squares) compares two residual sums of squares. When the columns of $\mathbf{X}$ are close to being [linearly dependent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent), very different coefficient [vectors](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) have nearly the same residual sum of squares. A [sketched solution](#def-sketched-least-squares) can then fit almost as well as $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}$ and still be far from it.

# Further reading

> **NOTE:**
>
> - Woodruff ([2014, chap. 2](#ref-woodruff2014sketching)): [subspace embeddings](sketched-least-squares.llms.md#def-subspace-embedding), [sparse embedding matrices](sketched-least-squares.llms.md#def-sparse-embedding), and [sketched least squares](sketched-least-squares.llms.md#def-sketched-least-squares).
> - Clarkson and Woodruff ([2017](#ref-clarkson2017lowrank)): the first [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) to use a [sparse embedding matrix](sketched-least-squares.llms.md#def-sparse-embedding) for a [least squares problem](sketched-least-squares.llms.md#def-sketched-least-squares), in time proportional to the number of entries of the data that are not 0.

# References

Clarkson, Kenneth L., and David P. Woodruff. 2017. “Low-Rank Approximation and Regression in Input Sparsity Time.” *Journal of the ACM* 63 (6): 1–45. <https://doi.org/10.1145/3019134>.

Nelson, Jelani, and Huy L. Nguyen. 2013. “OSNAP: Faster Numerical Linear Algebra Algorithms via Sparser Subspace Embeddings.” *2013 IEEE 54th Annual Symposium on Foundations of Computer Science*, 117–26. <https://doi.org/10.1109/FOCS.2013.21>.

Woodruff, David P. 2014. “Sketching as a Tool for Numerical Linear Algebra.” *Foundations and Trends in Theoretical Computer Science* 10 (1–2): 1–157. <https://doi.org/10.1561/0400000060>.

Back to top
