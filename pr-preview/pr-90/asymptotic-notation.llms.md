# Asymptotic notation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-24 22:32:14 (PST)

The cost of an algorithm depends on the size $n$ of its input. Asymptotic notation compares how two costs grow as $n$ grows, ignoring constant factors and small inputs.

## 1 Upper, lower and tight bounds

> **NOTE:**
>
> *Remark 1* (Where the notation is defined). These notes use the asymptotic notation that the [Recurrence Relations and Growth Rates](https://morrison-lab.github.io/mcs/chapters/recurrences-growth.html) page of [*Math for Computer Science*](https://morrison-lab.github.io/mcs/) defines. In each, a bound holds for every integer $n$ from some threshold $N$ on:
>
> - [big-O](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o), written $f(n) = {O\mathopen{}\left(g(n)\right)\mathclose{}}$: $f$ is at most a constant multiple of $g$;
> - [big-Omega](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-omega), written $f(n) = {\Omega\mathopen{}\left(g(n)\right)\mathclose{}}$: $f$ is at least a positive constant multiple of $g$;
> - [big-Theta](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-theta), written $f(n) = {\Theta\mathopen{}\left(g(n)\right)\mathclose{}}$: both the big-O and the big-Omega bound at once;
> - [little-o](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-little-o), written $f(n) = o(g(n))$: $f$ is at most any fixed fraction of $g$. Then we say that $g$ dominates $f$.
>
> The equals sign in this notation [is one-way](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#rem-big-o-equals-sign). So $n = {O\mathopen{}\left(n^2\right)\mathclose{}}$ is true. But $n^2 = {O\mathopen{}\left(n\right)\mathclose{}}$ is false.

[Figure 1](#fig-growth-rates) compares five rates that the examples on this site meet.

Show code

``` downlit
growth <- tibble::tibble(size = 1:20) |>
  dplyr::mutate(
    `log2(n)` = log2(size),
    n = size,
    `n log2(n)` = size * log2(size),
    `n^2` = size^2,
    `2^n` = 2^size
  ) |>
  tidyr::pivot_longer(-size, names_to = "rate", values_to = "cost") |>
  dplyr::filter(cost > 0) |>
  dplyr::mutate(
    rate = factor(rate, levels = c("log2(n)", "n", "n log2(n)", "n^2", "2^n"))
  )

ggplot2::ggplot(growth, ggplot2::aes(x = size, y = cost, color = rate)) +
  ggplot2::geom_line(linewidth = 1) +
  ggplot2::scale_y_log10(labels = scales::label_comma()) +
  ggplot2::labs(x = "input size n", y = "cost (log scale)", color = "rate") +
  ggplot2::theme_minimal()
```

[![Line plot of log base 2 of n, n, n log base 2 of n, n squared and 2 to the n for n from 1 to 20, on a logarithmic vertical axis. The 2 to the n curve rises far above the others.](asymptotic-notation_files/figure-html/fig-growth-rates-1.png)](asymptotic-notation_files/figure-html/fig-growth-rates-1.png "Figure 1: Five common growth rates for input sizes n from 1 to 20. The vertical axis is on a logarithmic scale, so equal distances up the axis multiply the cost by equal factors. From n = 5 on, the curves lie in the order of the legend, lowest first, and the exponential rate 2^n pulls away from the others.")

Figure 1: Five common growth rates for input sizes $n$ from 1 to 20. The vertical axis is on a logarithmic scale, so equal distances up the axis multiply the cost by equal factors. From $n = 5$ on, the curves lie in the order of the legend, lowest first, and the exponential rate $2^n$ pulls away from the others.

## 2 Examples

> **NOTE:**
>
> **Example 1 (A quadratic is** ${O\mathopen{}\left(n^2\right)\mathclose{}}$ but not ${O\mathopen{}\left(n\right)\mathclose{}}$) Let $f(n) = 3n^2 + 5n$.
>
> For $n \ge 5$, we have $5n \le n \cdot n = n^2$, so
>
> $$\begin{aligned}
> f(n)
> &= 3n^2 + 5n \\
> &\le 3n^2 + n^2 \\
> &= 4n^2.
> \end{aligned}$$
>
> [Figure 2](#fig-quadratic-big-o) shows the bound.
>
> Show code
>
> ``` downlit
> quadratic <- tibble::tibble(n = 0:15) |>
>   dplyr::mutate(
>     `3n^2` = 3 * n^2,
>     `f(n) = 3n^2 + 5n` = 3 * n^2 + 5 * n,
>     `4n^2` = 4 * n^2
>   ) |>
>   tidyr::pivot_longer(-n, names_to = "function", values_to = "value")
>
> ggplot2::ggplot(
>   quadratic,
>   ggplot2::aes(x = n, y = value, color = `function`)
> ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::geom_vline(xintercept = 5, linetype = "dashed") +
>   ggplot2::labs(x = "n", y = "value", color = NULL) +
>   ggplot2::theme_minimal()
> ```
>
> [![Line plot for n from 0 to 15 of 3 n squared, 3 n squared plus 5 n, and 4 n squared. The middle curve lies below 4 n squared from n equal to 5 on, where a dashed vertical line is drawn.](asymptotic-notation_files/figure-html/fig-quadratic-big-o-1.png)](asymptotic-notation_files/figure-html/fig-quadratic-big-o-1.png "Figure 2: The quadratic f(n) = 3n^2 + 5n between 3n^2 and 4n^2. The dashed line marks N = 5, from which f(n) \le 4n^2 holds.")
>
> Figure 2: The quadratic $f(n) = 3n^2 + 5n$ between $3n^2$ and $4n^2$. The dashed line marks $N = 5$, from which $f(n) \le 4n^2$ holds.
>
> So $f(n) = {O\mathopen{}\left(n^2\right)\mathclose{}}$, with $c = 4$ and $N = 5$ in the definition of [big-O](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o). Since $f(n) \ge 3n^2$ for every $n$, also $f(n) = {\Omega\mathopen{}\left(n^2\right)\mathclose{}}$ ([big-Omega](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-omega)), and so $f(n) = {\Theta\mathopen{}\left(n^2\right)\mathclose{}}$ ([big-Theta](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-theta)).
>
> But $f(n)$ is not ${O\mathopen{}\left(n\right)\mathclose{}}$. If it were, there would be $c > 0$ and $N$ with $3n^2 + 5n \le c \, n$ for every $n \ge N$. Dividing both sides by $n > 0$ gives $3n + 5 \le c$ for every $n \ge N$, which fails for any $n$ larger than both $N$ and $(c - 5)/3$.

> **NOTE:**
>
> **Example 2 (Counting the operations in an inner product)** For two vectors $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}, \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}\in \mathbb{R}^D$, the inner product is
>
> $$\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^\top \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}= x_1 z_1 + x_2 z_2 + \cdots + x_D z_D.$$
>
> Computing it takes $D$ multiplications, one for each product $x_d z_d$, and $D - 1$ additions to sum the $D$ products: $2D - 1$ arithmetic operations in all. Since $2D - 1 \le 2D$ for every $D \ge 1$, the cost is ${O\mathopen{}\left(D\right)\mathclose{}}$, with $D$ in the role of $n$, $c = 2$ and $N = 1$ in the definition of [big-O](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o). Since $2D - 1 \ge D$ for every $D \ge 1$, it is also ${\Omega\mathopen{}\left(D\right)\mathclose{}}$ ([big-Omega](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-omega)), so it is ${\Theta\mathopen{}\left(D\right)\mathclose{}}$ ([big-Theta](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-theta)). When a machine learning text says an inner product “costs ${O\mathopen{}\left(D\right)\mathclose{}}$”, it means this count of operations, up to a constant factor.
>
> [Figure 3](#fig-inner-product-timing) measures the same cost in time. It times base R’s `sum(x * z)`, which computes $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}^\top \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{z}}\vphantom{z}}$, for random vectors of each length $D$ from $2^8$ to $2^{22}$, taking the median of 21 runs at each length. The dashed line is $c D$ for the smallest $c$ that puts it on or above every measured time, so it plays the role of the bound ${O\mathopen{}\left(D\right)\mathclose{}}$. The measured times depend on the machine that rendered this page, but for large $D$ they grow in proportion to $D$, as the count of operations does.
>
> Show code
>
> ``` downlit
> set.seed(201)
> time_inner_product <- function(d, reps = 21) {
>   x <- stats::rnorm(d)
>   z <- stats::rnorm(d)
>   # Repeat short products so each timed run lasts long enough to measure.
>   repeats <- max(1, round(2e6 / d))
>   seconds <- replicate(reps, {
>     start <- proc.time()[["elapsed"]]
>     for (i in seq_len(repeats)) sum(x * z)
>     proc.time()[["elapsed"]] - start
>   })
>   stats::median(seconds) / repeats
> }
>
> timing <- tibble::tibble(dimension = 2^(8:22)) |>
>   dplyr::mutate(
>     seconds = vapply(dimension, time_inner_product, numeric(1))
>   )
> slope <- max(timing$seconds / timing$dimension)
>
> ggplot2::ggplot(timing, ggplot2::aes(x = dimension, y = seconds)) +
>   ggplot2::geom_function(
>     fun = function(d) slope * d,
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point() +
>   ggplot2::scale_x_log10(labels = scales::label_comma()) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(x = "vector length D", y = "seconds per inner product") +
>   ggplot2::theme_minimal()
> ```
>
> [![Log-log plot of seconds per inner product against vector length D from 256 to about 4 million. The points rise roughly along a straight line of slope 1, and a dashed straight line of slope 1 lies on or above all of them.](asymptotic-notation_files/figure-html/fig-inner-product-timing-1.png)](asymptotic-notation_files/figure-html/fig-inner-product-timing-1.png "Figure 3: Measured time of one inner product of two random vectors of length D, on logarithmic axes, with the line c D (dashed) for the smallest c that keeps it on or above every point.")
>
> Figure 3: Measured time of one inner product of two random vectors of length $D$, on logarithmic axes, with the line $c D$ (dashed) for the smallest $c$ that keeps it on or above every point.

## 3 Exercises

> **NOTE:**
>
> **Exercise 1 (Counting the operations in Horner’s rule)** *Horner’s rule* evaluates the polynomial $a_0 + a_1 t + a_2 t^2 + \cdots + a_D t^D$ at a number $t$, for $D \ge 1$, by nesting the products:
>
> $$a_0 + t \mathopen{}\left(a_1 + t \mathopen{}\left(a_2 + \cdots + t \mathopen{}\left(a_{D-1} + t a_D\right)\mathclose{} \cdots\right)\mathclose{}\right)\mathclose{}. \tag{1}$$
>
> Show that [Equation 1](#eq-horner) takes ${\Theta\mathopen{}\left(D\right)\mathclose{}}$ arithmetic operations.

> **NOTE:**
>
> *Solution 1*. Working from the innermost parentheses out, each of the $D$ levels multiplies the value so far by $t$ and then adds one coefficient, so [Equation 1](#eq-horner) takes $D$ multiplications and $D$ additions: $2D$ arithmetic operations in all. For every $D \ge 1$, the count $2D$ is at most $2 \cdot D$. So it is ${O\mathopen{}\left(D\right)\mathclose{}}$, with $c = 2$ and $N = 1$ in the definition of [big-O](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o). The count is also at least $1 \cdot D$, so it is ${\Omega\mathopen{}\left(D\right)\mathclose{}}$ ([big-Omega](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-omega)). Being both, it is ${\Theta\mathopen{}\left(D\right)\mathclose{}}$ ([big-Theta](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-theta)).

## Further reading

> **NOTE:**
>
> - Cormen et al. ([2009, chap. 3](#ref-cormen2009introduction)): asymptotic notation and the growth of common functions.

## References

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Back to top
