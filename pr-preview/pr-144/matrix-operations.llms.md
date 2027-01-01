# The cost of matrix operations

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 23:45:42 (PST)

Fitting and using a linear model comes down to products of matrices and vectors and to solving systems of linear equations. Finding a principal component takes products of the same kind. This page counts the arithmetic operations each one takes, in the [asymptotic notation](asymptotic-notation.llms.md) of the previous page, so that a claim such as “fitting costs ${O\mathopen{}\left(nD^2\right)\mathclose{}}$” has a derivation to point to.

## 1 Products

> **NOTE:**
>
> **Example 1 (Counting the operations in a matrix-vector product)** Let $\mathbf{A} \in \mathbb{R}^{n \times D}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^D$. Entry $i$ of $\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is the inner product of row $i$ of $\mathbf{A}$ with $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, which takes $2D - 1$ arithmetic operations ([inner product cost](asymptotic-notation.llms.md#exm-inner-product-cost)). The product has $n$ entries, so it takes $n (2D - 1)$ operations in all. For every $n, D \ge 1$,
>
> $$n D \le n (2D - 1) \le 2 n D, \tag{1}$$
>
> so the cost is ${\Theta\mathopen{}\left(nD\right)\mathclose{}}$: one operation, up to a constant factor, for each entry of $\mathbf{A}$. So computing the fitted values $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ of a linear model, with $n$ observations and $D$ coefficients in $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$, costs ${\Theta\mathopen{}\left(nD\right)\mathclose{}}$.

> **NOTE:**
>
> **Example 2 (Counting the operations in a matrix product)** Let $\mathbf{A} \in \mathbb{R}^{n \times D}$ and $\mathbf{B} \in \mathbb{R}^{D \times m}$. Entry $(i, j)$ of $\mathbf{A} \mathbf{B}$ is the inner product of row $i$ of $\mathbf{A}$ with column $j$ of $\mathbf{B}$, which takes $2D - 1$ arithmetic operations. The product has $n m$ entries, so it takes $n m (2D - 1)$ operations in all. For every $n, m, D \ge 1$,
>
> $$n m D \le n m (2D - 1) \le 2 n m D, \tag{2}$$
>
> so the cost is ${\Theta\mathopen{}\left(nmD\right)\mathclose{}}$. For two square matrices, with $n = m = D$, the cost is ${\Theta\mathopen{}\left(n^3\right)\mathclose{}}$.
>
> [Figure 1](#fig-matrix-product-timing) times R’s `%*%` on random square matrices of size $n$ from 64 to 1024, taking the median of 5 runs at each size, beside the line $c n^3$ for the smallest $c$ that keeps it on or above every time. R hands `%*%` to a linear-algebra library, so the times depend on that library and on the machine that rendered this page.
>
> Show code
>
> ``` downlit
> set.seed(201)
> time_matrix_product <- function(n, reps = 5) {
>   a <- matrix(stats::rnorm(n^2), n, n)
>   b <- matrix(stats::rnorm(n^2), n, n)
>   # Repeat small products so each timed run lasts long enough to measure.
>   repeats <- max(1, round(1e8 / n^3))
>   seconds <- replicate(reps, {
>     start <- proc.time()[["elapsed"]]
>     for (i in seq_len(repeats)) a %*% b
>     proc.time()[["elapsed"]] - start
>   })
>   stats::median(seconds) / repeats
> }
>
> timing <- tibble::tibble(size = 2^(6:10)) |>
>   dplyr::mutate(seconds = vapply(size, time_matrix_product, numeric(1)))
> constant <- max(timing$seconds / timing$size^3)
>
> ggplot2::ggplot(timing, ggplot2::aes(x = size, y = seconds)) +
>   ggplot2::geom_function(
>     fun = function(n) constant * n^3,
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point() +
>   ggplot2::scale_x_log10(breaks = timing$size) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(x = "matrix size n", y = "seconds per product") +
>   ggplot2::theme_minimal()
> ```
>
> [![Log-log plot of seconds per matrix product against matrix size n from 64 to 1024, with a dashed straight line of slope 3 that lies on or above every point.](matrix-operations_files/figure-html/fig-matrix-product-timing-1.png)](matrix-operations_files/figure-html/fig-matrix-product-timing-1.png "Figure 1: Measured time of one product of two random n \times n matrices, on logarithmic axes, with the line c n^3 (dashed) for the smallest c that keeps it on or above every point.")
>
> Figure 1: Measured time of one product of two random $n \times n$ matrices, on logarithmic axes, with the line $c n^3$ (dashed) for the smallest $c$ that keeps it on or above every point.

> **NOTE:**
>
> *Remark 1* (Faster matrix products). The count in [Example 2](#exm-matrix-product-cost) is for the method that computes each entry as an inner product. Strassen’s algorithm multiplies two $n \times n$ matrices with ${\Theta\mathopen{}\left(n^{\log_2 7}\right)\mathclose{}}$ arithmetic operations, where $\log_2 7 \approx 2.81$, by splitting each matrix into four blocks and forming the product from seven block products instead of eight ([Cormen et al. 2009, sec. 4.2](#ref-cormen2009introduction)). The inner-product method is still often the one used in practice, since the constant factor hidden in Strassen’s bound is larger and Strassen’s algorithm is less numerically stable ([Cormen et al. 2009, sec. 4.2](#ref-cormen2009introduction)).

## 2 Linear systems and least squares

> **NOTE:**
>
> **Theorem 1 (Solving a linear system takes cubic time)** Let $\mathbf{A} \in \mathbb{R}^{n \times n}$ be nonsingular, that is, [invertible](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-invertible-matrix), and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}} \in \mathbb{R}^n$. Gaussian elimination subtracts multiples of one equation from the others until the system is triangular. In the form of an LUP decomposition, which is an [LU factorization](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-lu) of a row permutation of $\mathbf{A}$, it finds the solution $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ of $\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}= \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{c}}\vphantom{c}}$ with ${\Theta\mathopen{}\left(n^3\right)\mathclose{}}$ arithmetic operations. Once the decomposition is computed, solving for each further right-hand side takes ${\Theta\mathopen{}\left(n^2\right)\mathclose{}}$ operations ([Cormen et al. 2009, sec. 28.1](#ref-cormen2009introduction)).

> **NOTE:**
>
> **Example 3 (The cost of least squares by the normal equations)** Let $\mathbf{X}\in \mathbb{R}^{n \times D}$ have [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent) columns, so that no column is a linear combination of the others, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$. The coefficient vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ that minimizes $\mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}$ solves the [normal equations](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-normal-equations)
>
> $${\mathbf{X}}^{\top} \mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}= {\mathbf{X}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}} \tag{3}$$
>
> ([Cormen et al. 2009, sec. 28.3](#ref-cormen2009introduction)). Solving them this way has three steps:
>
> 1.  Form the $D \times D$ matrix ${\mathbf{X}}^{\top} \mathbf{X}$. By [Example 2](#exm-matrix-product-cost), with $D$ rows, $n$ terms in each inner product and $D$ columns, this takes $D \cdot D \cdot (2n - 1)$ operations, which is ${\Theta\mathopen{}\left(nD^2\right)\mathclose{}}$.
> 2.  Form the vector ${\mathbf{X}}^{\top} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$. By [Example 1](#exm-matrix-vector-cost), with $D$ rows and $n$ columns, this takes $D (2n - 1)$ operations, which is ${\Theta\mathopen{}\left(nD\right)\mathclose{}}$.
> 3.  Solve the $D \times D$ system [Equation 3](#eq-normal-equations). Because the columns of $\mathbf{X}$ are linearly independent, ${\mathbf{X}}^{\top} \mathbf{X}$ is [nonsingular](https://morrison-lab.github.io/lads/linear-algebra-projections.html#thm-gram-invertible) ([Cormen et al. 2009, sec. 28.3](#ref-cormen2009introduction)), so this step takes ${\Theta\mathopen{}\left(D^3\right)\mathclose{}}$ operations by [Theorem 1](#thm-linear-system-cost).
>
> Since $nD \le nD^2$, the second step costs no more than the first, up to a constant factor, and the whole solve costs ${\Theta\mathopen{}\left(nD^2 + D^3\right)\mathclose{}}$. Linearly independent columns need $n \ge D$, so $D^3 = D \cdot D^2 \le n D^2$, and the cost is ${\Theta\mathopen{}\left(nD^2\right)\mathclose{}}$: linear in the number of observations, and quadratic in the number of coefficients.

## 3 Gradient descent

> **NOTE:**
>
> **Example 4 (The operations in one step of gradient descent)** [Gradient descent](https://morrison-lab.github.io/vcods/optimization-gradient-descent.html#def-gradient-descent) fits the same coefficients as [Equation 3](#eq-normal-equations) without solving a linear system. It starts from a guess ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(0)}} \in \mathbb{R}^D$ and improves it one step at a time. For the function $f(\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}) = \frac{1}{2} \mathopen{}\left\lVert\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right\rVert\mathclose{}^2$ and a fixed step length $s> 0$, the step from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t)}}$ to ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t+1)}}$ is
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t+1)}} = {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t)}} - s\, {\mathbf{X}}^{\top} \mathopen{}\left(\mathbf{X}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t)}} - \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\right)\mathclose{}.
> \tag{4}$$
>
> [Table 1](#tbl-gradient-step-cost) counts its operations from right to left.
>
> | Computation | Operations |
> |:---|---:|
> | multiply $\mathbf{X}$ by ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t)}}$ ([Example 1](#exm-matrix-vector-cost)) | $n (2D - 1)$ |
> | subtract $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ | $n$ |
> | multiply ${\mathbf{X}}^{\top}$ by the result ([Example 1](#exm-matrix-vector-cost)) | $D (2n - 1)$ |
> | multiply by $s$ | $D$ |
> | subtract from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t)}}$ | $D$ |
>
> Table 1: Arithmetic operations in one step of gradient descent for least squares, with $n$ observations and $D$ coefficients.
>
> The counts add up to
>
> $$\begin{aligned}
> n (2D - 1) + n + D (2n - 1) + D + D
> &= 2nD + 2nD + D
> && \text{(expand the products)}
> \\
> &= 4nD + D.
> && \text{(add the first two terms)}
> \end{aligned}
> \tag{5}$$
>
> Since $4nD + D \in [4nD, 5nD]$ for every $n \ge 1$, one step costs ${\Theta\mathopen{}\left(nD\right)\mathclose{}}$, the same as computing the fitted values $\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ once, up to a constant factor.

> **NOTE:**
>
> **Exercise 1 (Comparing steps with the Gram matrix)** Solving the [normal equations](#eq-normal-equations) starts by forming the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$. Suppose that each of its $D^2$ entries is computed as an inner product, as in [Example 3](#exm-least-squares-cost).
>
> Derive a bound on the number of steps of [gradient descent](https://morrison-lab.github.io/vcods/optimization-gradient-descent.html#def-gradient-descent) that take fewer operations in total than forming the Gram matrix.

> **NOTE:**
>
> *Solution 1*. By [Equation 5](#eq-gradient-step-cost), $t$ steps take $t (4nD + D) = tD (4n + 1)$ operations. By [Example 3](#exm-least-squares-cost), forming the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$ takes $D^2 (2n - 1)$ operations. If the steps take fewer, then
>
> $$\begin{aligned}
> tD (4n + 1) &< D^2 (2n - 1)
> && \text{(compare the counts)}
> \\
> t &< D \cdot \frac{2n - 1}{4n + 1}
> && \text{(divide by } D (4n + 1) > 0 \text{)}
> \\
> &< D \cdot \frac{1}{2}.
> && \text{(} 2 (2n - 1) < 4n + 1 \text{)}
> \end{aligned}
> \tag{6}$$

> **NOTE:**
>
> **Theorem 2 (Gradient descent takes fewer operations than the Gram matrix only before step** $D/2$) Let $\mathbf{X}\in \mathbb{R}^{n \times D}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$. If $t$ steps of [gradient descent](https://morrison-lab.github.io/vcods/optimization-gradient-descent.html#def-gradient-descent) for least squares take fewer arithmetic operations than forming the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$ entry by entry, then
>
> $$t < \frac{D}{2}.
> \tag{7}$$
>
> In words, gradient descent costs less than forming the Gram matrix only when it stops after fewer steps than half the number $D$ of coefficients.

> **NOTE:**
>
> **Example 5 (Five coefficients leave room for two steps)** [The `swiss` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/swiss.html), which come with R, record a fertility measure for 47 French-speaking provinces of Switzerland in about 1888, with five other measures of each province, such as the percentage of men working in agriculture. A linear model that predicts fertility from the other five, with every column centered at 0 and the five scaled to standard deviation 1, has $n = 47$ and $D = 5$. [Theorem 2](#thm-gradient-descent-steps) says that [gradient descent](https://morrison-lab.github.io/vcods/optimization-gradient-descent.html#def-gradient-descent) takes fewer operations than forming the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$ only if it stops after fewer than $5/2$ steps, which means at most 2.
>
> [Figure 2](#fig-gradient-descent-steps) shows how close to the least-squares coefficients $\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}$ each step gets, starting from ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(0)}} = \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ with the [step length that has the best guarantee](https://morrison-lab.github.io/vcods/optimization-step-length.html#thm-best-constant-step).
>
> Show code
>
> ``` downlit
> x <- scale(as.matrix(swiss[, -1]))
> y <- swiss$Fertility - mean(swiss$Fertility)
> n_obs <- nrow(x)
> n_coef <- ncol(x)
>
> gram <- crossprod(x)
> b_hat <- solve(gram, crossprod(x, y))
> eigenvalues <- eigen(gram)$values
> step_length <- 2 / (max(eigenvalues) + min(eigenvalues))
>
> n_steps <- 40
> relative_error <- numeric(n_steps + 1)
> b <- 0 * b_hat
> for (step in 0:n_steps) {
>   relative_error[step + 1] <- sqrt(sum((b - b_hat)^2) / sum(b_hat^2))
>   b <- b - step_length * crossprod(x, x %*% b - y)
> }
>
> step_cost <- 4 * n_obs * n_coef + n_coef
> gram_cost <- n_coef^2 * (2 * n_obs - 1)
> descent <- tibble::tibble(step = 0:n_steps, error = relative_error) |>
>   dplyr::mutate(operations = step * step_cost)
> steps_to_tenth <- min(descent$step[descent$error < 0.1])
>
> ggplot2::ggplot(descent, ggplot2::aes(x = operations, y = error)) +
>   ggplot2::geom_vline(xintercept = gram_cost, linetype = "dashed") +
>   ggplot2::geom_point() +
>   ggplot2::scale_x_continuous(labels = scales::label_comma()) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(x = "arithmetic operations", y = "relative error") +
>   ggplot2::theme_minimal()
> ```
>
> [![Points fall along a nearly straight line on a logarithmic vertical axis, from a relative error of 1 at no operations to less than 0.01 at about 38,000 operations. Only the starting point and the first two steps are to the left of a dashed vertical line near 2,300 operations.](matrix-operations_files/figure-html/fig-gradient-descent-steps-1.png)](matrix-operations_files/figure-html/fig-gradient-descent-steps-1.png "Figure 2: Relative error \mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t)}} - \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}\right\rVert\mathclose{} / \mathopen{}\left\lVert\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}\right\rVert\mathclose{} of gradient descent on the Swiss fertility data against the operations used so far, with one point for each step. The dashed line marks the operations that form the Gram matrix.")
>
> Figure 2: Relative error $\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}^{(t)}} - \hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}\right\rVert\mathclose{} / \mathopen{}\left\lVert\hat{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}}\right\rVert\mathclose{}$ of gradient descent on the Swiss fertility data against the operations used so far, with one point for each step. The dashed line marks the operations that form the Gram matrix.
>
> One step takes 945 operations, and forming the Gram matrix takes 2325, so 2 steps take fewer and 3 take more. After 2 steps the relative error is still 0.64, and it takes 16 steps to get below 0.1. Forming the Gram matrix is most of the work of the [normal equations](#eq-normal-equations) here, because the system left to solve has only 5 equations. So for these data the normal equations reach the exact answer in fewer operations than gradient descent needs for a rough one.
>
> The comparison changes when $D$ is large. With $D = 10{,}000$ coefficients and at least as many observations, almost 5,000 steps fit in the operations that form the Gram matrix.

## 4 Cholesky factors

> **NOTE:**
>
> **Exercise 2 (Counting the operations in one row of a Cholesky factor)** Let $\mathbf{A} \in \mathbb{R}^{D \times D}$ be a [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite) matrix. Let $\mathbf{L}$ be its [Cholesky factor](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-cholesky), the only [lower triangular matrix](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-lower-triangular-matrix) with positive diagonal entries that satisfies
>
> $$\mathbf{L} {\mathbf{L}}^{\top} = \mathbf{A}.
> \tag{8}$$
>
> Comparing entry $(i, j)$ of the two sides, for $j \le i$, gives the entries of $\mathbf{L}$ one row at a time:
>
> $$\ell_{ij} = \begin{cases}
> \dfrac{1}{\ell_{jj}} {\mathopen{}\left({a_{i j}} - \sum_{k=1}^{j-1} \ell_{ik} \, \ell_{jk}\right)\mathclose{}} & \text{if } j < i \\[2ex]
> \sqrt{{a_{i i}} - \sum_{k=1}^{i-1} \ell_{ik}^2} & \text{if } j = i
> \end{cases}
> \tag{9}$$
>
> Each division counts as one operation, as does each square root.
>
> Derive the number of arithmetic operations that [Equation 9](#eq-cholesky-entries) uses to compute row $i$ of $\mathbf{L}$.

> **NOTE:**
>
> *Solution 2*. An entry with $j < i$ takes $j - 1$ multiplications, $j - 1$ subtractions, and one division, which is $2j - 1$ operations. The diagonal entry takes $i - 1$ multiplications, $i - 1$ subtractions, and one square root, which is $2i - 1$ operations. So entry $j$ of row $i$ takes $2j - 1$ operations, for $j$ from $1$ to $i$. The whole row takes
>
> $$\begin{aligned}
> \sum_{j=1}^{i} (2j - 1)
> &= 2 \sum_{j=1}^{i} j - i
> && \text{(split the sum)}
> \\
> &= 2 \cdot \frac{i (i + 1)}{2} - i
> && \text{(sum of 1 to } i \text{)}
> \\
> &= i (i + 1) - i
> && \text{(divide 2 by 2)}
> \\
> &= i^2.
> && \text{(expand and subtract)}
> \end{aligned}
> \tag{10}$$

> **NOTE:**
>
> **Theorem 3 (Computing a Cholesky factor takes about** $D^3/3$ operations) Let $\mathbf{A} \in \mathbb{R}^{D \times D}$ be [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix) and [positive definite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#def-positive-definite). Computing its [Cholesky factor](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-cholesky) by [Equation 9](#eq-cholesky-entries) takes this number of arithmetic operations, counting a square root as one:
>
> $$1^2 + 2^2 + \cdots + D^2 = \frac{D (D + 1) (2D + 1)}{6}
> \tag{11}$$
>
> In words, the cost is ${\Theta\mathopen{}\left(D^3\right)\mathclose{}}$, and for large $D$ the count is close to a third of $D^3$.

> **NOTE:**
>
> *Proof*. Row $i$ of the factor takes $i^2$ operations by [Equation 10](#eq-cholesky-row-count), and there are $D$ rows, so the count is the sum of the first $D$ squares. The [formula for that sum](https://morrison-lab.github.io/mcs/chapters/induction.html#exr-squares-sum-faded) is the right-hand side of [Equation 11](#eq-cholesky-count).
>
> For every $D \ge 1$, $D + 1 \in [D, 2D]$ and $2D + 1 \in [2D, 3D]$. The two smaller ends give the lower bound on the count. The two larger ends give the upper bound:
>
> $$\frac{D (D + 1) (2D + 1)}{6} \in \mathopen{}\left[\frac{D \cdot D \cdot 2D}{6}, \; \frac{D \cdot 2D \cdot 3D}{6}\right]\mathclose{}
> \tag{12}$$
>
> The lower bound is $D^3 / 3$ and the upper bound is $D^3$, so the cost is ${\Theta\mathopen{}\left(D^3\right)\mathclose{}}$. Divided by $D^3$, the count is $\mathopen{}\left(1 + 1/D\right)\mathclose{} \mathopen{}\left(2 + 1/D\right)\mathclose{} / 6$, which approaches $1/3$ as $D$ grows.

> **NOTE:**
>
> **Example 6 (Factoring a Gram matrix takes fewer operations than forming it)** A linear model for the `swiss` data of [Example 5](#exm-gradient-descent-steps) has $n = 47$ observations and $D = 5$ coefficients. Its [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$ is [symmetric](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-symmetric-matrix). The columns of $\mathbf{X}$ are [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent), so it is also [positive definite](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-pd-gram). The code computes the [Cholesky factor](https://morrison-lab.github.io/lads/linear-algebra-cholesky.html#thm-cholesky) of that matrix by [Equation 9](#eq-cholesky-entries), and adds up the operations as it goes:
>
> Show code
>
> ``` downlit
> x <- scale(as.matrix(swiss[, -1]))
> gram <- crossprod(x)
> n_obs <- nrow(x)
> n_coef <- ncol(x)
>
> chol_factor <- 0 * gram
> n_operations <- 0
> for (i in seq_len(n_coef)) {
>   for (j in seq_len(i)) {
>     k <- seq_len(j - 1)
>     rest <- gram[i, j] - sum(chol_factor[i, k] * chol_factor[j, k])
>     chol_factor[i, j] <- if (j < i) {
>       rest / chol_factor[j, j]
>     } else {
>       sqrt(rest)
>     }
>     n_operations <- n_operations + 2 * length(k) + 1
>   }
> }
> n_operations
> #> [1] 55
> ```
>
> The count agrees with [Theorem 3](#thm-cholesky-cost): $5 \cdot 6 \cdot 11 / 6 = 55$. Forming the Gram matrix took 2,325 operations by [Example 3](#exm-least-squares-cost), so factoring it adds about 2.4% to that count.
>
> [Figure 3](#fig-cholesky-cost) compares the two counts for 47 observations and 1 to 47 coefficients. With more coefficients than observations, the columns could not be linearly independent. The factor takes fewer operations than the Gram matrix for every number of coefficients in the figure. [Least squares](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-least-squares) through the [normal equations](#eq-normal-equations) needs both steps, and forming the Gram matrix is the larger one.
>
> Show code
>
> ``` downlit
> counts <- tidyr::expand_grid(
>   coefficients = seq_len(n_obs),
>   step = c("form the Gram matrix", "compute its Cholesky factor")
> ) |>
>   dplyr::mutate(
>     step = factor(step, levels = unique(step)),
>     operations = dplyr::if_else(
>       step == "form the Gram matrix",
>       coefficients^2 * (2 * n_obs - 1),
>       coefficients * (coefficients + 1) * (2 * coefficients + 1) / 6
>     )
>   )
>
> ggplot2::ggplot(
>   counts,
>   ggplot2::aes(
>     x = coefficients,
>     y = operations,
>     color = step,
>     linetype = step
>   )
> ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::geom_point(
>     data = dplyr::filter(counts, coefficients == n_coef),
>     size = 3,
>     show.legend = FALSE
>   ) +
>   ggplot2::scale_y_log10(labels = scales::label_comma()) +
>   ggplot2::scale_color_manual(values = c("#0072B2", "#D55E00")) +
>   ggplot2::labs(
>     x = "number of coefficients D",
>     y = "arithmetic operations",
>     color = NULL,
>     linetype = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two rising curves on a logarithmic vertical axis, for 1 to 47 coefficients. The curve for the Gram matrix is above the curve for the Cholesky factor everywhere. At 5 coefficients the counts are 2,325 and 55, and at 47 coefficients they are about 205,000 and 36,000.](matrix-operations_files/figure-html/fig-cholesky-cost-1.png)](matrix-operations_files/figure-html/fig-cholesky-cost-1.png "Figure 3: Operations that form the Gram matrix of 47 observations, and operations that compute its Cholesky factor, against the number of coefficients. The points are the counts for the swiss data.")
>
> Figure 3: Operations that form the Gram matrix of 47 observations, and operations that compute its Cholesky factor, against the number of coefficients. The points are the counts for the `swiss` data.

## 5 Principal components

> **NOTE:**
>
> **Definition 1 (Power iteration)**  
>
> Let $\mathbf{X}\in \mathbb{R}^{n \times D}$, and let ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(0)}} \in \mathbb{R}^D$ be a [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector). **Power iteration** is an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) that repeats one step: multiply the current [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) by the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$, then divide the result by its length ([Wikipedia contributors 2026](#ref-wikipedia_power_iteration)).
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t+1)}} = \frac{{\mathbf{X}}^{\top} \mathopen{}\left(\mathbf{X}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}\right)\mathclose{}}{\mathopen{}\left\lVert{\mathbf{X}}^{\top} \mathopen{}\left(\mathbf{X}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}\right)\mathclose{}\right\rVert\mathclose{}}
> \tag{13}$$
>
> The product is computed from right to left, as in Blum et al. ([2018, sec. 3.7.1](#ref-blum2018foundations)). The step is defined as long as its numerator is not $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$.

> **NOTE:**
>
> **Exercise 3 (Counting the operations in one step of power iteration)** One step of [power iteration](#def-power-iteration) computes $\mathbf{X}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}$ first, and then multiplies the result by ${\mathbf{X}}^{\top}$. The length in the denominator of [Equation 13](#eq-power-step) is the square root of an inner product. Each division counts as one operation, as does the square root.
>
> Derive the number of arithmetic operations in one step.

> **NOTE:**
>
> *Solution 3*. [Table 2](#tbl-power-step-cost) counts the operations in the order they run.
>
> | Computation | Operations |
> |:---|---:|
> | multiply $\mathbf{X}$ by ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}$ ([Example 1](#exm-matrix-vector-cost)) | $n (2D - 1)$ |
> | multiply ${\mathbf{X}}^{\top}$ by the result ([Example 1](#exm-matrix-vector-cost)) | $D (2n - 1)$ |
> | take the inner product of the new [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) with itself | $2D - 1$ |
> | take the square root | $1$ |
> | divide each entry by the length | $D$ |
>
> Table 2: Arithmetic operations in one step of [power iteration](#def-power-iteration) for a matrix with $n$ rows and $D$ columns.
>
> The counts add up to
>
> $$\begin{aligned}
> &n (2D - 1) + D (2n - 1) + (2D - 1) + 1 + D
> \\
> &\quad= 2nD - n + 2nD - D + 2D + D
> && \text{(expand)}
> \\
> &\quad= 4nD - n + 2D.
> && \text{(add)}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> **Theorem 4 (Each step of power iteration takes about** $4nD$ operations)  
>
> Let $\mathbf{X}\in \mathbb{R}^{n \times D}$. If each step computes $\mathbf{X}{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}$ before it multiplies by ${\mathbf{X}}^{\top}$, then $t$ steps of [power iteration](#def-power-iteration) take this number of arithmetic operations, counting a square root as one:
>
> $$t \mathopen{}\left(4nD - n + 2D\right)\mathclose{}
> \tag{15}$$
>
> In words, one step costs ${\Theta\mathopen{}\left(nD\right)\mathclose{}}$. Forming the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$ first costs ${\Theta\mathopen{}\left(nD^2\right)\mathclose{}}$, by [Example 3](#exm-least-squares-cost), before the first step can start.

> **NOTE:**
>
> *Proof*. The solution to [Exercise 3](#exr-power-step-cost) counts the operations in one step, and the $t$ steps repeat the same work.
>
> The matrix has at least one row and one column: $n \ge 1$ and $D \ge 1$. For the lower bound, $n \le nD$ and $2D \ge 0$, so one step takes at least $4nD - nD = 3nD$ operations. For the upper bound, $-n \le 0$ and $D \le nD$, so one step takes at most $4nD + 2nD = 6nD$ operations.

> **NOTE:**
>
> **Theorem 5 (If the largest eigenvalue is unique, the error of power iteration shrinks by a constant factor at every step)** Let $\mathbf{X}\in \mathbb{R}^{n \times D}$ have at least two columns, $D \ge 2$. Let $\lambda_1, \ldots, \lambda_D$ be the [eigenvalues](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) of the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) ${\mathbf{X}}^{\top} \mathbf{X}$ in decreasing order. Assume that the largest eigenvalue is unique: $\lambda_1 > \lambda_2$. Let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1, \ldots, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_D$ be [orthonormal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthonormal-vectors) [eigenvectors](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) for these eigenvalues, in the same order. Start [power iteration](#def-power-iteration) from a [unit vector](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-unit-vector) ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(0)}}$ that is not orthogonal to the first eigenvector: ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1}^{\top} {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(0)}} \ne 0$. Measure the error $r_t$ at step $t$ by the length of the part of ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}$ orthogonal to $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1$, divided by the length of the part along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1$:
>
> $$r_t = \frac{\mathopen{}\left\lVert{{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}} - \mathopen{}\left({\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1}^{\top} {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}\right)\mathclose{} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1\right\rVert\mathclose{}}{\mathopen{}\left|{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1}^{\top} {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}\right|\mathclose{}}
> \tag{16}$$
>
> Then every step is defined, and the error after any number of steps $t$ satisfies
>
> $$r_t \le {\mathopen{}\left(\frac{\lambda_2}{\lambda_1}\right)\mathclose{}}^{t} \, r_0.
> \tag{17}$$
>
> In words, each step brings the direction closer to the first eigenvector. The smaller the second eigenvalue is, as a fraction of the first, the fewer steps are needed.

> **NOTE:**
>
> *Proof*. The matrix ${\mathbf{X}}^{\top} \mathbf{X}$ is [symmetric and positive semidefinite](https://morrison-lab.github.io/lads/linear-algebra-definite-matrices.html#thm-gram-properties), so [orthonormal eigenvectors exist](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#thm-spectral), and every [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) is at least 0. The largest eigenvalue $\lambda_1$ is strictly larger than $\lambda_2$. It is therefore positive.
>
> Let $c_j = {\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_j}^{\top} {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}$ denote the coefficient of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_j$ in ${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}}$. The eigenvectors are an orthonormal basis, so
>
> $${{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(t)}} = \sum_{j=1}^{D} c_j \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_j
> \tag{18}$$
>
> The part along $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1$ has length $\mathopen{}\left|c_1\right|\mathclose{}$. The other eigenvectors are orthonormal, so [Equation 16](#eq-power-error) becomes
>
> $$r_t^2 = \frac{c_2^2 + \cdots + c_D^2}{c_1^2}.
> \tag{19}$$
>
> Multiplying by ${\mathbf{X}}^{\top} \mathbf{X}$ multiplies each $c_j$ by $\lambda_j$. If $c_1 \ne 0$, then $\lambda_1 c_1 \ne 0$, so the result is not $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{0}}\vphantom{0}}$ and the step is defined. Dividing by the length divides every coefficient by the same positive number, which leaves their ratios unchanged. Therefore
>
> $$\begin{aligned}
> &r_{t+1}^2
> \\
> &\quad= \frac{\lambda_2^2 c_2^2 + \cdots + \lambda_D^2 c_D^2}{\lambda_1^2 c_1^2} \\
> &\qquad \text{(multiply)}
> \\
> &\quad\le \frac{\lambda_2^2 \mathopen{}\left(c_2^2 + \cdots + c_D^2\right)\mathclose{}}{\lambda_1^2 c_1^2} \\
> &\qquad \text{(} \lambda_j \le \lambda_2 \text{)}
> \\
> &\quad= {\mathopen{}\left(\frac{\lambda_2}{\lambda_1}\right)\mathclose{}}^{2} r_t^2. \\
> &\qquad \text{(substitute)}
> \end{aligned}
> \tag{20}$$
>
> So each step multiplies the error by at most $\lambda_2 / \lambda_1$, and the new first coefficient is again not 0. Starting from ${\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{v}}\vphantom{v}}_1}^{\top} {{\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{u}}\vphantom{u}}}^{(0)}} \ne 0$, repeating the argument $t$ times gives [Equation 17](#eq-power-rate).

> **NOTE:**
>
> **Example 7 (The first principal component of a volcano’s elevations)** [The `volcano` data](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/volcano.html) come with R. They are the elevations of Maunga Whau, a volcano in Auckland, on a grid of points 10 meters apart. The matrix has $n = 87$ rows and $D = 61$ columns. With every column centered at 0, the [eigenvector](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvector) of ${\mathbf{X}}^{\top} \mathbf{X}$ for the largest [eigenvalue](https://morrison-lab.github.io/lads/linear-algebra-decompositions.html#def-eigenvalue) is the direction of the [first principal component](https://morrison-lab.github.io/lds/chapters/dimensionality-reduction.html#sec-pca).
>
> [Figure 4](#fig-power-iteration) follows [power iteration](#def-power-iteration) from a [vector](https://morrison-lab.github.io/lads/linear-algebra-vectors.html#def-column-vector) with equal entries.
>
> Show code
>
> ``` downlit
> x <- scale(volcano, scale = FALSE)
> n_obs <- nrow(x)
> n_coef <- ncol(x)
>
> eigen_gram <- eigen(crossprod(x))
> first <- eigen_gram$vectors[, 1]
> shrink <- eigen_gram$values[2] / eigen_gram$values[1]
>
> n_steps <- 5
> error <- numeric(n_steps + 1)
> u <- rep(1, n_coef) / sqrt(n_coef)
> for (step in 0:n_steps) {
>   along <- sum(first * u)
>   error[step + 1] <- sqrt(sum((u - along * first)^2)) / abs(along)
>   product <- crossprod(x, x %*% u)
>   u <- product / sqrt(sum(product^2))
> }
>
> step_cost <- 4 * n_obs * n_coef - n_obs + 2 * n_coef
> gram_cost <- n_coef^2 * (2 * n_obs - 1)
> power <- tibble::tibble(step = 0:n_steps, error = error) |>
>   dplyr::mutate(bound = shrink^step * error[1]) |>
>   tidyr::pivot_longer(c(error, bound), names_to = "quantity")
>
> ggplot2::ggplot(
>   power,
>   ggplot2::aes(x = step * step_cost, y = value, shape = quantity)
> ) +
>   ggplot2::geom_vline(xintercept = gram_cost, linetype = "dashed") +
>   ggplot2::geom_point(size = 2) +
>   ggplot2::scale_shape_manual(values = c(bound = 1, error = 16)) +
>   ggplot2::scale_x_continuous(labels = scales::label_comma()) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(
>     x = "arithmetic operations", y = "error (ratio of lengths)", shape = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two sets of points fall along nearly straight lines on a logarithmic vertical axis. The error falls from about 0.4 at no operations to about 0.0000002 after 5 steps, near 106,000 operations, and the bound stays above it at every later step. A dashed vertical line is far to the right of all the points, near 644,000 operations.](matrix-operations_files/figure-html/fig-power-iteration-1.png)](matrix-operations_files/figure-html/fig-power-iteration-1.png "Figure 4: Error of power iteration on the volcano elevations, and the bound of Theorem 5, against the operations used so far, with one point for each step. The dashed line marks the operations that form the Gram matrix.")
>
> Figure 4: Error of power iteration on the volcano elevations, and the bound of [Theorem 5](#thm-power-iteration-rate), against the operations used so far, with one point for each step. The dashed line marks the operations that form the Gram matrix.
>
> The second eigenvalue is 0.067 times the first, so [Theorem 5](#thm-power-iteration-rate) promises that each step makes the error at least 14 times smaller. One step takes 21,263 operations by [Theorem 4](#thm-power-step-cost), and forming the [Gram matrix](https://morrison-lab.github.io/lads/linear-algebra-column-null-space.html#def-gram-matrix) takes 643,733. So 30 steps fit in the operations that form the Gram matrix, and 2 steps are enough for an error below 0.001.
>
> Power iteration finds one direction. When the first two eigenvalues are nearly equal, the ratio in [Equation 17](#eq-power-rate) is near 1, and many steps can be needed.

## 6 Exercises

> **NOTE:**
>
> **Exercise 4 (The order of two products)** Let $\mathbf{A} \in \mathbb{R}^{n \times n}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^n$. Show that computing $\mathbf{A} \mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ as $\mathbf{A} \mathopen{}\left(\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}$ takes ${\Theta\mathopen{}\left(n^2\right)\mathclose{}}$ arithmetic operations, while computing it as $\mathopen{}\left(\mathbf{A} \mathbf{A}\right)\mathclose{} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ takes ${\Theta\mathopen{}\left(n^3\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 4*. By [Example 1](#exm-matrix-vector-cost) with $D = n$, each product of $\mathbf{A}$ with a vector takes $n (2n - 1)$ operations. Computing $\mathbf{A} \mathopen{}\left(\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}$ takes two such products, so $2n (2n - 1) = 4n^2 - 2n$ operations. For every $n \ge 1$,
>
> $$2n^2 \le 4n^2 - 2n \le 4n^2,$$
>
> so this order costs ${\Theta\mathopen{}\left(n^2\right)\mathclose{}}$.
>
> By [Example 2](#exm-matrix-product-cost) with $m = D = n$, the product $\mathbf{A} \mathbf{A}$ takes $n^2 (2n - 1)$ operations, and multiplying the result by $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ takes $n (2n - 1)$ more, so $\mathopen{}\left(n^2 + n\right)\mathclose{} (2n - 1)$ in all. For every $n \ge 1$, $n^2 + n \le 2n^2$ and $2n - 1 \le 2n$ give the upper bound, and $n^2 + n \ge n^2$ and $2n - 1 \ge n$ give the lower bound:
>
> $$n^3 \le \mathopen{}\left(n^2 + n\right)\mathclose{} (2n - 1) \le 4n^3,$$
>
> and this order costs ${\Theta\mathopen{}\left(n^3\right)\mathclose{}}$. Multiplying the vector first takes fewer operations, by a factor of order $n$.

> **NOTE:**
>
> **Exercise 5 (The cost of one pass in batches)** Split the $n$ observations into $n / B$ batches of $B$ observations each, where $B$ divides $n$. A batch step replaces $\mathbf{X}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ in [Equation 4](#eq-gradient-step) by the $B$ rows of $\mathbf{X}$ and the $B$ entries of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}$ that belong to one batch.
>
> Compare the operations in one batch step, and in the $n / B$ steps that use every batch once, with the operations in one step on all $n$ observations.

> **NOTE:**
>
> *Solution 5*. A batch step is [Equation 4](#eq-gradient-step) with $B$ observations in place of $n$, so by [Equation 5](#eq-gradient-step-cost) it takes $4BD + D$ operations. Since $4BD + D \in [4BD, 5BD]$, it costs ${\Theta\mathopen{}\left(BD\right)\mathclose{}}$, which does not depend on the number of observations.
>
> The $n / B$ steps of one pass take
>
> $$\frac{n}{B} \mathopen{}\left(4BD + D\right)\mathclose{} = 4nD + \frac{nD}{B}
> \tag{21}$$
>
> operations. For every batch size $B \ge 1$ this count is between $4nD$ and $5nD$, so one pass costs ${\Theta\mathopen{}\left(nD\right)\mathclose{}}$, the same as one step on all the observations, up to a constant factor. The pass takes $n / B$ steps for that cost instead of one.

## Further reading

> **NOTE:**
>
> - Cormen et al. ([2009, secs. 4.2 and chapter 28](#ref-cormen2009introduction)): Strassen’s algorithm for matrix multiplication, solving systems of linear equations by LUP decomposition, and least-squares solutions.

## References

Blum, Avrim, John Hopcroft, and Ravindran Kannan. 2018. *Foundations of Data Science*. <https://www.cs.cornell.edu/jeh/book.pdf>.

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Wikipedia contributors. 2026. *Power Iteration — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Power_iteration>.

Back to top
