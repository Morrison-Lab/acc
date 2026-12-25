# The cost of matrix operations

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-24 23:28:34 (PST)

Fitting and using a linear model comes down to products of matrices and vectors and to solving systems of linear equations. This page counts the arithmetic operations each one takes, in the [asymptotic notation](asymptotic-notation.llms.md) of the previous page, so that a claim such as “fitting costs ${O\mathopen{}\left(nD^2\right)\mathclose{}}$” has a derivation to point to.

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
> **Example 3 (The cost of least squares by the normal equations)** Let $\mathbf{X}\in \mathbb{R}^{n \times D}$ have [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent) columns, so that no column is a linear combination of the others, and let $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\in \mathbb{R}^n$. The coefficient vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}$ that minimizes $\|\mathbf{X}\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{\beta}}\vphantom{\beta}}- \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{y}}\vphantom{y}}\|_2$ solves the [normal equations](https://morrison-lab.github.io/lads/linear-algebra-least-squares.html#def-normal-equations)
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

## 3 Exercises

> **NOTE:**
>
> **Exercise 1 (The order of two products)** Let $\mathbf{A} \in \mathbb{R}^{n \times n}$ and $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in \mathbb{R}^n$. Show that computing $\mathbf{A} \mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ as $\mathbf{A} \mathopen{}\left(\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}$ takes ${\Theta\mathopen{}\left(n^2\right)\mathclose{}}$ arithmetic operations, while computing it as $\mathopen{}\left(\mathbf{A} \mathbf{A}\right)\mathclose{} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ takes ${\Theta\mathopen{}\left(n^3\right)\mathclose{}}$.

> **NOTE:**
>
> *Solution 1*. By [Example 1](#exm-matrix-vector-cost) with $D = n$, each product of $\mathbf{A}$ with a vector takes $n (2n - 1)$ operations. Computing $\mathbf{A} \mathopen{}\left(\mathbf{A} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}$ takes two such products, so $2n (2n - 1) = 4n^2 - 2n$ operations. For every $n \ge 1$,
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

## Further reading

> **NOTE:**
>
> - Cormen et al. ([2009, secs. 4.2 and chapter 28](#ref-cormen2009introduction)): Strassen’s algorithm for matrix multiplication, solving systems of linear equations by LUP decomposition, and least-squares solutions.

## References

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Back to top
