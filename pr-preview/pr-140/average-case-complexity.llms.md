# Average-case complexity

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 18:28:33 (PST)

An [NP-complete problem](reductions.llms.md#def-np-complete) may have hard inputs that nobody ever meets. A [distributional problem](#def-distributional-problem) draws its inputs at random. The theory of such problems needs [its own notion of a fast algorithm](#def-average-polynomial-time) and [its own reductions](#def-average-reduction). With them, [bounded halting is as hard on average as a whole class of problems](#thm-bounded-halting-complete).

# 1 Random inputs

> **NOTE:**
>
> **Definition 1 (Distributional problem)** Let $m$ be a polynomial with [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) values, which is strictly increasing: $m(n) < m(n + 1)$ for every $n$. A **distributional problem** is a pair $(L, D)$ of a [decision problem](p-and-np.llms.md#def-decision-problem) $L$ and a sequence $D = (D_1, D_2, \dots)$. Each $D_n$ is a [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) on the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of length $m(n)$, and $X_n$ denotes an input drawn from it ([Wikipedia contributors 2026](#ref-wikipedia_average-case_complexity)). Since $m$ is strictly increasing, the length of an input determines $n$. This definition is adapted from Bogdanov and Trevisan ([2006, sec. 2.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> **Example 1 (Three colors are rarely enough for a random graph)** Let $L$ be the set of [graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph) whose vertices have a [coloring](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-coloring) with three colors. Let $D_n$ be the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of a random graph on $n$ vertices, written as $n^2$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) that say which pairs of vertices are joined. Each pair of different vertices has one fair coin, and an edge joins the pair if the coin shows heads. So the two bits of a pair agree, and the bit of a vertex with itself is always $0$. Then $(L, D)$ is a [distributional problem](#def-distributional-problem).
>
> Four vertices that are all joined to each other need four colors. [Figure 1](#fig-random-graph-colors) shows how often a random graph has such a group.
>
> Show code
>
> ``` downlit
> set.seed(1)
>
> has_joined_group <- function(vertices) {
>   joined <- matrix(FALSE, vertices, vertices)
>   coins <- stats::runif(vertices * (vertices - 1) / 2)
>   joined[upper.tri(joined)] <- coins < 0.5
>   groups <- t(utils::combn(vertices, 4))
>   pairs <- utils::combn(4, 2)
>   all_joined <- rep(TRUE, nrow(groups))
>   for (k in seq_len(ncol(pairs))) {
>     all_joined <- all_joined & joined[groups[, pairs[, k]]]
>   }
>   any(all_joined)
> }
>
> group_shares <- tibble::tibble(vertices = seq(4, 20, by = 2))
> group_shares$share <- vapply(
>   group_shares$vertices,
>   function(n) mean(replicate(400, has_joined_group(n))),
>   numeric(1)
> )
>
> ggplot2::ggplot(group_shares, ggplot2::aes(vertices, share)) +
>   ggplot2::geom_line(color = "gray60") +
>   ggplot2::geom_point() +
>   ggplot2::ylim(0, 1) +
>   ggplot2::labs(x = "number of vertices", y = "share of graphs") +
>   ggplot2::theme_minimal()
> ```
>
> [![Points for graphs with 4 to 20 vertices. The share is close to 0 for 4 vertices, passes one half between 8 and 10 vertices, and is close to 1 from 14 vertices on.](average-case-complexity_files/figure-html/fig-random-graph-colors-1.png)](average-case-complexity_files/figure-html/fig-random-graph-colors-1.png "Figure 1: Share of 400 random graphs that have four vertices all joined to each other.")
>
> Figure 1: Share of 400 random graphs that have four vertices all joined to each other.
>
> So a search through all groups of four settles nearly every large random graph.

# 2 Fast on average

> **NOTE:**
>
> **Example 2 (One slow input can dominate the mean)** The input $X_n$ of an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ is a [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Let $t_A(x)$ be the number of steps that $A$ takes on the string $x$: $2^n$ steps on the string of $n$ zeros, and $n$ steps on every other string. Its [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of steps is small:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[t_A(X_n)\right]\mathclose{}} &= 2^{-n} \cdot 2^n + (1 - 2^{-n}) \cdot n \\
> &\le n + 1.
> \end{aligned}
> \tag{1}$$
>
> A slower machine $B$ takes $k^2$ steps where $A$ takes $k$. The string of zeros now adds $2^{-n} \cdot 2^{2 n}$ to the mean, which is $2^n$. [Figure 2](#fig-mean-running-time) shows both means.
>
> Show code
>
> ``` downlit
> mean_steps <- tibble::tibble(
>   bits = rep(2:30, times = 2),
>   power = rep(c(1, 2), each = 29),
>   algorithm = ifelse(power == 1, "A", "B"),
>   steps = 2^((power - 1) * bits) + (1 - 2^-bits) * bits^power
> )
>
> ggplot2::ggplot(
>   mean_steps,
>   ggplot2::aes(bits, steps, color = algorithm, linetype = algorithm)
> ) +
>   ggplot2::geom_line() +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(x = "bits of input", y = "expected steps") +
>   ggplot2::theme_minimal()
> ```
>
> [![Two curves for inputs of 2 to 30 bits. The curve for A stays below 32 steps. The curve for B, which squares every number of steps, becomes a straight rising line and ends near one billion.](average-case-complexity_files/figure-html/fig-mean-running-time-1.png)](average-case-complexity_files/figure-html/fig-mean-running-time-1.png "Figure 2: Expected number of steps on a uniform string. The vertical axis is logarithmic.")
>
> Figure 2: Expected number of steps on a uniform string. The vertical axis is logarithmic.
>
> So “the mean is at most a polynomial” is not a good definition: a small change of the machine changes the answer.

> **NOTE:**
>
> **Definition 2 (Polynomial time on average)** Let $(L, D)$ be a [distributional problem](#def-distributional-problem), and let $A$ be an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) that [decides](models-of-computation.llms.md#def-tm-computes) $L$. Let $t_A(x)$ be its number of steps on the input $x$. The algorithm $A$ takes **polynomial time on average** if there are a polynomial $p$ and a constant $\varepsilon> 0$ such that slow inputs are rare:
>
> $${\Pr\mathopen{}\left(t_A(X_n) \ge s\right)\mathclose{}} \le \frac{p(n)}{s^\varepsilon}
> \quad \text{for every } n \text{ and every } s > 0
> \tag{2}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 2.2.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> **Example 3 (Both machines pass the definition)** Take $A$ and $B$ from [Example 2](#exm-mean-running-time). The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $A$ takes at least $s$ steps is $1$ for $s \le n$. It is $2^{-n}$ for larger $s$ up to $2^n$, and $0$ for $s$ above $2^n$. So it never exceeds $n / s$, and $A$ takes [polynomial time on average](#def-average-polynomial-time) with exponent $1$.
>
> The machine $B$ takes at least $s$ steps exactly when $A$ takes at least $\sqrt{s}$. So $B$ passes with exponent $1/2$ and the same polynomial. [Figure 3](#fig-average-polynomial-time) shows both bounds for $n = 10$.
>
> Show code
>
> ``` downlit
> input_bits <- 10
> slow_inputs <- tidyr::expand_grid(
>   machine = c("A", "B"),
>   log_steps = seq(0, 20, by = 0.02)
> ) |>
>   dplyr::mutate(
>     power = ifelse(machine == "A", 1, 2),
>     base_steps = 2^(log_steps / power),
>     exact = dplyr::case_when(
>       base_steps <= input_bits ~ 1,
>       base_steps <= 2^input_bits ~ 2^-input_bits
>     ),
>     bound = input_bits / base_steps
>   ) |>
>   dplyr::filter(bound >= 2^-12)
>
> ggplot2::ggplot(slow_inputs, ggplot2::aes(x = 2^log_steps)) +
>   ggplot2::geom_line(
>     ggplot2::aes(y = exact, linetype = "probability"),
>     na.rm = TRUE
>   ) +
>   ggplot2::geom_line(ggplot2::aes(y = bound, linetype = "bound")) +
>   ggplot2::facet_wrap(ggplot2::vars(machine)) +
>   ggplot2::scale_x_log10() +
>   ggplot2::scale_y_log10() +
>   ggplot2::scale_linetype_manual(
>     values = c(probability = "solid", bound = "dashed")
>   ) +
>   ggplot2::labs(
>     x = "number of steps, s", y = "probability", linetype = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two panels, one per machine. In each, a solid step line starts at 1, falls to about one in a thousand and stays there, and a dashed straight line falls from the upper left. The dashed line never goes below the solid line and touches it at the corner where that line falls, at 10 steps for A and at 100 steps for B. For B the dashed line is half as steep.](average-case-complexity_files/figure-html/fig-average-polynomial-time-1.png)](average-case-complexity_files/figure-html/fig-average-polynomial-time-1.png "Figure 3: Probability of at least s steps for inputs of 10 bits, and the bound in the definition. Both axes are logarithmic.")
>
> Figure 3: Probability of at least $s$ steps for inputs of 10 bits, and the bound in the definition. Both axes are logarithmic.

> **NOTE:**
>
> **Proposition 1 (A polynomially slower machine keeps polynomial time on average)** Suppose that $A$ takes [polynomial time on average](#def-average-polynomial-time) with the polynomial $p$ and the constant $\varepsilon$. Let $B$ be a polynomially slower machine with the same answers: for some [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $k$, it takes at most $t_A(x)^k$ steps on every input $x$. Then $B$ also takes polynomial time on average:
>
> $${\Pr\mathopen{}\left(t_B(X_n) \ge s\right)\mathclose{}} \le \frac{p(n)}{s^{\varepsilon/ k}}.
> \tag{3}$$

> **NOTE:**
>
> *Proof*. An input with $t_B(x) \ge s$ has $t_A(x) \ge s^{1/k}$. By [Definition 2](#def-average-polynomial-time), the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of such an input is at most $p(n) / \mathopen{}\left(s^{1/k}\right)\mathclose{}^\varepsilon$, which is the right side of [Equation 3](#eq-slower-machine).

> **NOTE:**
>
> **Example 4 (Cubing every number of steps)** The machine $A$ in [Example 2](#exm-mean-running-time) takes [polynomial time on average](#def-average-polynomial-time) with $p(n) = n$ and $\varepsilon= 1$. Let $B$ take $k^3$ steps where $A$ takes $k$. Then [Proposition 1](#prp-slower-machine) gives the bound $n / s^{1/3}$ for $B$. For $n = 10$ and $s = 10^6$, the bound is
>
> $$\frac{10}{\mathopen{}\left(10^6\right)\mathclose{}^{1/3}} = \frac{1}{10}.
> \tag{4}$$
>
> The true [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is smaller: only the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of ten zeros takes $B$ that long, and it has probability $2^{-10}$.

> **NOTE:**
>
> **Proposition 2 (A polynomial mean of a power is enough)** Let $A$ [decide](models-of-computation.llms.md#def-tm-computes) $L$ for the [distributional problem](#def-distributional-problem) $(L, D)$. Suppose that ${\mathbb{E}\mathopen{}\left[t_A(X_n)^\varepsilon\right]\mathclose{}} \le p(n)$ for a polynomial $p$, a constant $\varepsilon> 0$, and every $n$. Then $A$ takes [polynomial time on average](#def-average-polynomial-time):
>
> $${\Pr\mathopen{}\left(t_A(X_n) \ge s\right)\mathclose{}} \le \frac{p(n)}{s^\varepsilon}
> \tag{5}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 2.2.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ has $t_A(X_n) \ge s$ if and only if $t_A(X_n)^\varepsilon\ge s^\varepsilon$. [Markov’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-markov) bounds the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of the second event by the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) divided by $s^\varepsilon$.

> **NOTE:**
>
> **Example 5 (A small mean of the square root)** The machine $B$ in [Example 2](#exm-mean-running-time) takes the square of the number of steps of $A$. So the square root of $t_B(X_n)$ is $t_A(X_n)$, whose mean is small:
>
> $${\mathbb{E}\mathopen{}\left[t_B(X_n)^{1/2}\right]\mathclose{}} \le n + 1
> \tag{6}$$
>
> By [Proposition 2](#prp-mean-of-power) with $\varepsilon= 1/2$, $B$ takes [polynomial time on average](#def-average-polynomial-time). Its own mean number of steps is above $2^n$ all the same.

> **NOTE:**
>
> **Theorem 1 (Three-coloring a random graph takes polynomial time on average)** Take the [distributional problem](#def-distributional-problem) $(L, D)$ in [Example 1](#exm-random-graph-colors). Some [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ [decides](models-of-computation.llms.md#def-tm-computes) whether a random [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph) has a [coloring](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-coloring) with three colors, and its [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of steps is at most a polynomial $p$:
>
> $${\mathbb{E}\mathopen{}\left[t_A(X_n)\right]\mathclose{}} \le p(n).
> \tag{7}$$

> **NOTE:**
>
> *Proof*. The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) first tests every group of four vertices. If the four are all joined to each other, it rejects the [graph](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph). Otherwise it tries all $3^n$ ways to give each vertex one of three colors. For some polynomial $q$, the first part takes at most $q(n)$ steps, and the second part takes at most $3^n q(n)$ steps.
>
> Let $K$ be the event that no group of four is all joined. Let $n \ge 4$, and let $m$ be the largest [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) number with $4 m \le n$. Put $4 m$ of the vertices in four rows, with positions $0, \dots, m - 1$ in each row. For each $a$ and $b$ from $0$ to $m - 1$, form a group with one vertex per row. Its positions are the [remainders](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) of $a$, $b$, $a + b$, and $a + 2 b$ after division by $m$.
>
> The positions in any two rows determine $a$ and $b$, because $m$ is odd. So two of these $m^2$ groups never share two vertices, and they use different coins. Each group is all joined with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-6} = 1/64$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others:
>
> $${\Pr\mathopen{}\left(K\right)\mathclose{}} \le \mathopen{}\left(\frac{63}{64}\right)\mathclose{}^{m^2}.
> \tag{8}$$
>
> The second part runs only if $K$ happens:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[t_A(X_n)\right]\mathclose{}} &\le q(n) + {\Pr\mathopen{}\left(K\right)\mathclose{}} \cdot 3^n q(n) \\
> &\le q(n) \mathopen{}\left(1 + 3^n \mathopen{}\left(\frac{63}{64}\right)\mathclose{}^{m^2}\right)\mathclose{}.
> \end{aligned}
> \tag{9}$$
>
> Here $m$ is larger than $n / 4 - 2$, so the exponent $m^2$ grows like $n^2 / 16$, and the product in the last row tends to $0$. It is therefore below some constant for every $n$, which gives a polynomial bound.

> **NOTE:**
>
> **Example 6 (The bound helps only for large graphs)** The product $3^n (63/64)^{m^2}$ in [Equation 9](#eq-random-three-coloring-mean) bounds the work of the second part. [Table 1](#tbl-random-three-coloring) shows its size for two numbers of vertices.
>
> | Vertices $n$ | Length $m$ of a row | $3^n$ | $(63/64)^{m^2}$ | Product |
> |---:|---:|---:|---:|---:|
> | $1000$ | $249$ | about $10^{477}$ | about $10^{-424}$ | about $10^{53}$ |
> | $2000$ | $499$ | about $10^{954}$ | about $10^{-1703}$ | about $10^{-749}$ |
>
> Table 1: The two factors of the bound on the second part.
>
> With $2000$ vertices the second part adds almost nothing to the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of steps. The bound for $1000$ vertices is far from exact, because the proof uses only a few of the groups of four vertices.

> **NOTE:**
>
> *Remark 1* (An algorithm with a clock rarely fails). Let the [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ take [polynomial time on average](#def-average-polynomial-time), and stop it after $(p(n) / \delta)^{1 / \varepsilon}$ steps, for some positive number $\delta < 1$. By [Equation 2](#eq-average-polynomial-time), it is unfinished with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $\delta$. The number of steps is at most a polynomial in $n / \delta$. So in [polynomial time](p-and-np.llms.md#def-runs-in-time) the algorithm settles all inputs but a share of $1 / n^{10}$, and it knows which ones it left open. Bogdanov and Trevisan ([2006](#ref-bogdanov2006average)) show in section 2.2.1 that such a clock gives an equivalent definition.

# 3 The class distNP

> **NOTE:**
>
> **Definition 3 (Computable distributions)** Let $D$ be the sequence of [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of a [distributional problem](#def-distributional-problem). For two [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $x$ and $y$ of length $m(n)$, let $x \le y$ compare them as binary numbers. The sequence $D$ is **polynomial-time computable** if some [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) computes the exact value of
>
> $$F_n(x) = {\Pr\mathopen{}\left(X_n \le x\right)\mathclose{}}
> \tag{10}$$
>
> from $n$ and $x$ in time polynomial in $n$. This definition is adapted from Bogdanov and Trevisan ([2006, sec. 2.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> **Example 7 (Bits from a biased coin)** Let $D_n$ be the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) that are $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$. A [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $y < x$ first differs from $x$ at a place where $x$ has a $1$. So $F_n(x)$ is a sum with one term per $1$ in $x$, plus the probability of $x$ itself. For $x = 101$, the strings below it start with $0$ or with $100$:
>
> $$\begin{aligned}
> F_3(101) &= \frac{1}{4} + \frac{3}{4} \cdot\frac{1}{4} \cdot\frac{1}{4}
> + \frac{3}{4} \cdot\frac{1}{4} \cdot\frac{3}{4} \\
> &= \frac{28}{64}.
> \end{aligned}
> \tag{11}$$
>
> The sum has at most $n + 1$ terms, so $D$ is [computable in polynomial time](#def-computable-distribution) although it covers $2^n$ strings. [Figure 4](#fig-computable-distribution) shows all eight values for $n = 3$.
>
> Show code
>
> ``` downlit
> toss_strings <- c("000", "001", "010", "011", "100", "101", "110", "111")
> ones <- c(0, 1, 1, 2, 1, 2, 2, 3)
> toss_values <- tibble::tibble(
>   string = toss_strings,
>   total = cumsum(3^ones)
> )
>
> ggplot2::ggplot(toss_values, ggplot2::aes(string, total / 64)) +
>   ggplot2::geom_col(fill = "lightblue", color = "gray40") +
>   ggplot2::geom_text(
>     ggplot2::aes(label = paste0(total, "/64")),
>     vjust = -0.4,
>     size = 3
>   ) +
>   ggplot2::ylim(0, 1.1) +
>   ggplot2::labs(x = "string, x", y = "probability") +
>   ggplot2::theme_minimal()
> ```
>
> [![Eight bars that rise from left to right, labeled 1, 4, 7, 16, 19, 28, 37 and 64 sixty-fourths, for the strings 000 to 111. The last bar rises the most, from 37 to 64.](average-case-complexity_files/figure-html/fig-computable-distribution-1.png)](average-case-complexity_files/figure-html/fig-computable-distribution-1.png "Figure 4: Probability of drawing a string at most x, for three bits from a biased coin.")
>
> Figure 4: Probability of drawing a string at most $x$, for three bits from a biased coin.

> **NOTE:**
>
> **Definition 4 (The class distNP)** The class **distNP** consists of the [distributional problems](#def-distributional-problem) with a [decision problem](p-and-np.llms.md#def-decision-problem) in [NP](p-and-np.llms.md#def-class-np) and [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) that are [computable in polynomial time](#def-computable-distribution):
>
> $$\text{distNP} = {\mathopen{}\left\{(L, D) : L \in \mathrm{NP}\text{ and } D \text{ is computable in polynomial time}\right\}\mathclose{}}
> \tag{12}$$
>
> (adapted from [Arora and Barak 2009, chap. 18](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 8 (Three-coloring a random graph is in distNP)** Take the [distributional problem](#def-distributional-problem) $(L, D)$ in [Example 1](#exm-random-graph-colors). A [coloring](https://morrison-lab.github.io/dsc/chapters/coloring-matchings.html#def-coloring) with three colors is a short [certificate](p-and-np.llms.md#def-class-np), so $L$ is in [NP](p-and-np.llms.md#def-class-np).
>
> To compute $F_n(x)$, look at the first place where a smaller [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) differs from $x$. There $x$ has a $1$, and the smaller string has a $0$. For each such place, the [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) up to it fix the results of some number $c$ of coins, or contradict each other. So $F_n(x)$ is a sum of at most $n^2 + 1$ [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), each of them $2^{-c}$ or $0$, and $D$ is [computable in polynomial time](#def-computable-distribution).

> **NOTE:**
>
> *Remark 2* (P versus NP, on average). If P equals NP, then every problem in [distNP](#def-dist-np) has an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) that takes [polynomial time on average](#def-average-polynomial-time). Nobody knows whether the converse holds: P might differ from NP even though every problem in distNP is fast on average. Bogdanov and Trevisan ([2006](#ref-bogdanov2006average)) discuss in chapter 7 why the two questions are hard to connect.

# 4 Reductions that respect the inputs

> **NOTE:**
>
> **Definition 5 (Reduction between distributional problems)** Let $(L, D)$ and $(L', D')$ be [distributional problems](#def-distributional-problem), with inputs $X_n$ and $X'_n$. The first one **reduces on average** to the second if there are polynomials $q$ and $r$ with [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) values, and a function $f$ that some [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) computes in [polynomial time](p-and-np.llms.md#def-runs-in-time), with these properties:
>
> - *Correct answers.* For every input $x$ of $D_n$, $x \in L$ if and only if $f(x) \in L'$.
> - *Domination.* No output of $f$ is much more likely than it is under $D'$:
>
> $${\Pr\mathopen{}\left(f(X_n) = y\right)\mathclose{}} \le q(n) \cdot{\Pr\mathopen{}\left(X'_{r(n)} = y\right)\mathclose{}}
> \quad \text{for every } n \text{ and every } y
> \tag{13}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 3.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> **Example 9 (Repeating the input breaks domination)** Let $f(x) = x x$ repeat a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), and let $L'$ be the set of strings $x x$ with $x \in L$. The answers are correct. Now draw $X_n$ [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from the strings of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and $X'_{2n}$ uniformly from those of $2 n$ bits:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(f(X_n) = x x\right)\mathclose{}} &= 2^{-n}, \\
> {\Pr\mathopen{}\left(X'_{2n} = x x\right)\mathclose{}} &= 2^{-2n}.
> \end{aligned}
> \tag{14}$$
>
> The first [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is $2^n$ times the second, which no polynomial $q(n)$ covers. So $f$ does not show that $(L, D)$ [reduces on average](#def-average-reduction) to $(L', D')$. An [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) for $L'$ may be slow on exactly the repeated strings. They are rare under $D'$, but $f$ produces nothing else, as [Figure 5](#fig-doubled-strings) shows.
>
> Show code
>
> ``` downlit
> two_bits <- c("00", "01", "10", "11")
> four_bits <- paste0(rep(two_bits, each = 4), rep(two_bits, times = 4))
> doubled <- four_bits %in% paste0(two_bits, two_bits)
> repeated_bars <- tibble::tibble(
>   string = rep(four_bits, times = 2),
>   source = rep(c("repeated pair", "uniform string"), each = 16),
>   probability = c(doubled / 4, rep(1 / 16, times = 16))
> )
>
> ggplot2::ggplot(repeated_bars, ggplot2::aes(string, probability)) +
>   ggplot2::geom_col(fill = "lightblue", color = "gray40") +
>   ggplot2::facet_wrap(ggplot2::vars(source), ncol = 1) +
>   ggplot2::labs(x = "string", y = "probability") +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(axis.text.x = ggplot2::element_text(angle = 90))
> ```
>
> [![Two rows of bars over the sixteen strings of four bits. In the upper row, only 0000, 0101, 1010 and 1111 have bars, each of height one quarter. In the lower row, all sixteen bars have height one sixteenth.](average-case-complexity_files/figure-html/fig-doubled-strings-1.png)](average-case-complexity_files/figure-html/fig-doubled-strings-1.png "Figure 5: Probability of each string of four bits for a repeated random pair of bits, and for a uniform string.")
>
> Figure 5: Probability of each string of four bits for a repeated random pair of bits, and for a uniform string.

> **NOTE:**
>
> **Theorem 2 (A fast algorithm on average carries over through a reduction)** Suppose that $(L, D)$ [reduces on average](#def-average-reduction) to $(L', D')$ through $f$, and that $A'$ [decides](models-of-computation.llms.md#def-tm-computes) $L'$ in [polynomial time on average](#def-average-polynomial-time). Then the first problem also has a fast [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) on average. The algorithm $A$ with $A(x) = A'(f(x))$ decides $L$, and for some polynomial $p$ and some constant $\varepsilon> 0$,
>
> $${\Pr\mathopen{}\left(t_A(X_n) \ge s\right)\mathclose{}} \le \frac{p(n)}{s^\varepsilon}
> \tag{15}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 3.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. [The function](#def-average-reduction) $f$ gives correct answers, so $A$ [decides](models-of-computation.llms.md#def-tm-computes) $L$.
>
> Let $p'$ and $\varepsilon$ belong to $A'$ in [Definition 2](#def-average-polynomial-time). A smaller $\varepsilon$ also works for $s \ge 1$, so let $\varepsilon\le 1$. Let $Y$ be the set of [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $y$ with $t_{A'}(y) \ge s$. Domination bounds the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $f(X_n)$ is one of them:
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(t_{A'}(f(X_n)) \ge s\right)\mathclose{}} \\
> &\quad= \sum_{y \in Y} {\Pr\mathopen{}\left(f(X_n) = y\right)\mathclose{}} && \text{(add)} \\
> &\quad\le q(n) \sum_{y \in Y} {\Pr\mathopen{}\left(X'_{r(n)} = y\right)\mathclose{}} && \text{(dominate)} \\
> &\quad= q(n) \cdot{\Pr\mathopen{}\left(t_{A'}(X'_{r(n)}) \ge s\right)\mathclose{}} && \text{(collect)} \\
> &\quad\le \frac{q(n) \, p'(r(n))}{s^\varepsilon}. && \text{(bound)}
> \end{aligned}
> \tag{16}$$
>
> Computing $f(x)$ adds at most $c(n) \ge 1$ steps for some polynomial $c$. If $t_A(x) \ge s$, then $c(n) \ge s / 2$ or $t_{A'}(f(x)) \ge s / 2$.
>
> - If $s \le 2 c(n)$, then $2 c(n) / s^\varepsilon$ is at least $1$, so it bounds every probability.
> - If $s > 2 c(n)$, then $t_{A'}(f(x)) \ge s / 2$. Use [Equation 16](#eq-average-reduction-bound) with $s / 2$ in place of $s$. Since $\varepsilon\le 1$, we have $(s / 2)^\varepsilon\ge s^\varepsilon/ 2$, so the probability is at most $2 q(n) \, p'(r(n)) / s^\varepsilon$.
>
> So [Equation 15](#eq-average-reduction-result) holds with $p(n) = 2 c(n) + 2 q(n) \, p'(r(n))$. For $s < 1$, it holds because $p(n) \ge 1$.

> **NOTE:**
>
> **Example 10 (Strings that start with a one)** Let $D'_n$ be [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) on the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and let $D_n$ be uniform on those that start with $1$. For any [decision problem](p-and-np.llms.md#def-decision-problem) $L$, the function $f(x) = x$ [reduces](#def-average-reduction) $(L, D)$ to $(L, D')$ on average, because no string is more than twice as likely under $D_n$:
>
> $${\Pr\mathopen{}\left(X_n = y\right)\mathclose{}} \le 2 \cdot{\Pr\mathopen{}\left(X'_n = y\right)\mathclose{}}.
> \tag{17}$$
>
> So let an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) take a million steps or more on at most one input in $1000$ under $D'_n$. Under $D_n$ it does so on at most two inputs in $1000$.

# 5 A complete problem

> **NOTE:**
>
> **Proposition 3 (Likely strings can be coded with few bits)** Let $X_n$ have [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) that are [computable in polynomial time](#def-computable-distribution). Some function $C$, computable in polynomial time, gives different [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of length $m(n)$ different codewords. Each codeword has at most $m(n) + 1$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). If a string $x$ has a large [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\Pr\mathopen{}\left(X_n = x\right)\mathclose{}}$, then its codeword $C(x)$ is short:
>
> $${\Pr\mathopen{}\left(X_n = x\right)\mathclose{}} \le 2 \cdot 2^{-{\mathopen{}\left|C(x)\right|\mathclose{}}}
> \tag{18}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 3.2](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. Let the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $x$ have [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $P$. If $P \le 2^{-m(n)}$, then let $C(x) = 0 x$. The $m(n) + 1$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) of this codeword give [Equation 18](#eq-likely-strings-short).
>
> If $P > 2^{-m(n)}$, then let $a$ be the value of $F_n$ at the string before $x$, or $0$ if $x$ is the first one. The interval $(a, F_n(x)]$ has length $P$. Let $z$ be the shortest string such that the binary fraction $0.z1$ lies in this interval, and let $C(x) = 1 z$.
>
> Let $k$ be the smallest [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) with $2^{-k} < P$. An interval longer than $2^{-k}$ contains a multiple of $2^{-k}$. If the interval contains $1$, then it also contains the multiple $1 - 2^{-k}$. So it has a multiple of $2^{-k}$ strictly between $0$ and $1$. It is $0.z1$ for a string $z$ of at most $k - 1$ bits. The codeword $C(x)$ therefore has at most $k$ bits. By the choice of $k$, $P \le 2 \cdot 2^{-k}$, which gives [Equation 18](#eq-likely-strings-short). Also $k \le m(n)$, so some [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) finds $z$ in [polynomial time](p-and-np.llms.md#def-runs-in-time).
>
> Codewords of the first kind start with $0$ and contain $x$. Codewords of the second kind start with $1$, and their fractions $0.z1$ lie in intervals that do not overlap. So different strings of length $m(n)$ have different codewords.

> **NOTE:**
>
> **Example 11 (Codewords for three biased bits)** Take the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of three biased [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) from [Example 7](#exm-computable-distribution), and code them as in the proof of [Proposition 3](#prp-likely-strings-short). Four strings have [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $1/8$, so their codewords are $0000$, $0001$, $0010$, and $0100$. [Figure 6](#fig-likely-strings-short) shows the other four. The most likely one, $111$, has the interval $(37/64, 1]$. It contains $3/4$, which is $0.11$ in binary, so $z = 1$ and $C(111) = 11$.
>
> Show code
>
> ``` downlit
> pieces <- tibble::tibble(
>   string = c("000", "001", "010", "011", "100", "101", "110", "111"),
>   end = c(1, 4, 7, 16, 19, 28, 37, 64) / 64,
>   start = c(0, end[-8])
> )
> marks <- tibble::tibble(
>   string = c("011", "101", "110", "111"),
>   fraction = c(1 / 4, 3 / 8, 1 / 2, 3 / 4),
>   codeword = c("10", "101", "1", "11")
> )
> inside <- pieces[match(marks$string, pieces$string), ]
> stopifnot(
>   marks$fraction > inside$start,
>   marks$fraction <= inside$end
> )
>
> ggplot2::ggplot(pieces) +
>   ggplot2::geom_rect(
>     ggplot2::aes(xmin = start, xmax = end, ymin = 0, ymax = 1),
>     fill = "aliceblue",
>     color = "gray40"
>   ) +
>   ggplot2::geom_text(
>     ggplot2::aes((start + end) / 2, 1.25, label = string),
>     data = inside
>   ) +
>   ggplot2::geom_point(ggplot2::aes(fraction, 0.5), data = marks) +
>   ggplot2::geom_text(
>     ggplot2::aes(fraction, -0.3, label = codeword),
>     data = marks,
>     color = "blue"
>   ) +
>   ggplot2::labs(x = "probability", y = NULL) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(
>     axis.text.y = ggplot2::element_blank(),
>     panel.grid = ggplot2::element_blank()
>   )
> ```
>
> [![A line from 0 to 1 cut into eight pieces. Four short pieces have no dot. Dots mark one quarter in the piece of 011, three eighths in the piece of 101, one half in the piece of 110, and three quarters in the piece of 111. Their codewords are 10, 101, 1 and 11.](average-case-complexity_files/figure-html/fig-likely-strings-short-1.png)](average-case-complexity_files/figure-html/fig-likely-strings-short-1.png "Figure 6: Intervals of the eight strings. A dot marks the binary fraction that gives the codeword.")
>
> Figure 6: Intervals of the eight strings. A dot marks the binary fraction that gives the codeword.

> **NOTE:**
>
> **Definition 6 (Bounded halting problem)** An input of the **bounded halting problem** BH is a triple $(w, z, 1^N)$. Here $w$ and $z$ are [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $1$ to $N$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and $1^N$ is a string of $N$ ones. The triple is in BH if the [Turing machine](models-of-computation.llms.md#def-turing-machine) $M_w$ [described by](models-of-computation.llms.md#def-tm-description) $w$ accepts $(z, u)$ within $N$ steps for some string $u$ of at most $N$ bits.
>
> To draw the input $T_N$, draw two lengths [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from $1$ to $N$, and then uniform strings $w$ and $z$ of these lengths:
>
> $${\Pr\mathopen{}\left(T_N = (w, z, 1^N)\right)\mathclose{}} = \frac{1}{N^2} \cdot 2^{-{\mathopen{}\left|w\right|\mathclose{}}} \cdot 2^{-{\mathopen{}\left|z\right|\mathclose{}}}
> \tag{19}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 3.2](#ref-bogdanov2006average)).

> **NOTE:**
>
> **Example 12 (The probability of one triple)**  
>
> Take the triple $(01, 110, 1111)$, which has $N = 4$. Each of the two lengths has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/4$. Then $01$ is one of $4$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), and $110$ is one of $8$. By [Equation 19](#eq-bounded-halting), the triple has probability
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(T_4 = (01, 110, 1111)\right)\mathclose{}} &= \frac{1}{16} \cdot\frac{1}{4} \cdot\frac{1}{8} \\
> &= \frac{1}{512}.
> \end{aligned}
> \tag{20}$$

> **NOTE:**
>
> **Theorem 3 (Bounded halting is complete for distNP)** The [bounded halting problem](#def-bounded-halting) with the inputs $T_N$ is in [distNP](#def-dist-np), and every problem $(L, D)$ in distNP [reduces on average](#def-average-reduction) to it. For some fixed [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $w$ and polynomial $N(n)$, such a function $f$ satisfies
>
> $${\Pr\mathopen{}\left(X_n = x\right)\mathclose{}} \le 2^{{\mathopen{}\left|w\right|\mathclose{}} + 5} n^2 N(n)^2 \cdot{\Pr\mathopen{}\left(T_{N(n)} = f(x)\right)\mathclose{}}
> \tag{21}$$
>
> ([Levin 1986](#ref-levin1986average); adapted from [Bogdanov and Trevisan 2006, sec. 3.2](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. *[Bounded halting](#def-bounded-halting) is in [distNP](#def-dist-np).* A [universal machine](models-of-computation.llms.md#thm-universal-tm) checks the [certificate](p-and-np.llms.md#def-class-np) $u$ by running $M_w$ for $N$ steps. Encode a triple as a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of length $2 N + 2$: $w$, then a $1$, then zeros up to length $N + 1$, and the same for $z$. For each choice of the two lengths, counting the pairs $(w, z)$ that come before a given one takes [polynomial time](p-and-np.llms.md#def-runs-in-time), so the [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) are [computable](#def-computable-distribution).
>
> *Every problem in distNP [reduces on average](#def-average-reduction) to bounded halting.* Let $V$ check the certificates for $L$, and let $C$ be the code from [Proposition 3](#prp-likely-strings-short). Inputs of different lengths may share a codeword, so put $n$ in front of it. Let $\bar{n}$ be the number $n$ in binary with every digit doubled, followed by $01$, which has at most $2 \log_2 n + 4$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). The doubled digits show where $\bar{n}$ ends. Some [Turing machine](models-of-computation.llms.md#def-turing-machine) $M_w$ takes $z$ and a pair $u = (x, v)$. The length of $x$ gives $n$, and $M_w$ rejects if no $D_n$ has [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of that length. The machine accepts if $z = \bar{n} C(x)$ and $V(x, v) = 1$. Its [description](models-of-computation.llms.md#def-tm-description) $w$ depends only on $(L, D)$. Let $N(n)$ be a polynomial that is at least the length of $w$, of $\bar{n} C(x)$, and of $u$, and at least the number of steps of $M_w$. Let
>
> $$f(x) = \mathopen{}\left(w, \bar{n} C(x), 1^{N(n)}\right)\mathclose{}.
> \tag{22}$$
>
> For one $n$, the code gives different strings different codewords, so $M_w$ accepts $(\bar{n} C(x), u)$ for some $u$ if and only if $x \in L$. For domination, use [Equation 18](#eq-likely-strings-short) and then [Equation 19](#eq-bounded-halting):
>
> $$\begin{aligned}
> &{\Pr\mathopen{}\left(X_n = x\right)\mathclose{}} \\
> &\quad\le 2 \cdot 2^{-{\mathopen{}\left|C(x)\right|\mathclose{}}} && \text{(code)} \\
> &\quad\le 32 n^2 \cdot 2^{-{\mathopen{}\left|\bar{n} C(x)\right|\mathclose{}}} && \text{(prefix)} \\
> &\quad= 32 n^2 \cdot 2^{{\mathopen{}\left|w\right|\mathclose{}}} N(n)^2 \cdot{\Pr\mathopen{}\left(T_{N(n)} = f(x)\right)\mathclose{}}. && \text{(solve)}
> \end{aligned}
> \tag{23}$$
>
> The factor is a polynomial in $n$, because $w$ is fixed.

> **NOTE:**
>
> **Example 13 (The factor for one input)** Let $n = 8$, let the codeword $C(x)$ have $3$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and let $w$ have $100$ bits. In binary $n$ is $1000$, so $\bar{n}$ is $1100000001$, and $\bar{n} C(x)$ has $13$ bits. With $N = N(8)$, the two sides of the comparison are
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X_8 = x\right)\mathclose{}} &\le 2 \cdot 2^{-3}, \\
> {\Pr\mathopen{}\left(T_N = f(x)\right)\mathclose{}} &= \frac{1}{N^2} \cdot 2^{-100} \cdot 2^{-13}.
> \end{aligned}
> \tag{24}$$
>
> Their ratio is at most $2^{111} N^2$, which is the factor in [Theorem 3](#thm-bounded-halting-complete): $2^{100 + 5} \cdot 8^2 \cdot N^2$. Most of it comes from the $100$ bits of $w$, which are the same for every $n$.

> **NOTE:**
>
> *Remark 3* (Few natural problems are known to be complete). By [Theorem 2](#thm-average-reduction) and [Theorem 3](#thm-bounded-halting-complete), one [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) for [bounded halting](#def-bounded-halting) that is fast on average would make every problem in [distNP](#def-dist-np) fast on average. Many natural problems are [NP-complete](reductions.llms.md#def-np-complete), such as [satisfiability](reductions.llms.md#def-sat). No such wealth of natural complete problems is known for distNP ([Bogdanov and Trevisan 2006, chap. 8](#ref-bogdanov2006average)). An ordinary [reduction](reductions.llms.md#def-reduction) turns ordinary inputs into very special ones, which domination does not allow.

# 6 Possible worlds

> **NOTE:**
>
> *Remark 4* (Five worlds that may be ours). Impagliazzo ([1995](#ref-impagliazzo1995personal)) sorted the open questions into five possible worlds, shown in [Table 2](#tbl-five-worlds). Each world is consistent with everything that is proved today.
>
> | World | What is true there |
> |:---|:---|
> | Algorithmica | P equals NP. |
> | Heuristica | P differs from NP, but [distNP](#def-dist-np) is fast on average. |
> | Pessiland | Some of distNP is slow on average, but no [one-way function](cryptography.llms.md#def-one-way-function) exists. |
> | Minicrypt | One-way functions exist, but no cipher works without a shared key. |
> | Cryptomania | Two people who never met can agree on a secret key in public. |
>
> Table 2: Impagliazzo’s five worlds.
>
> In Pessiland, some problems in [distNP](#def-dist-np) are slow on average, but that hardness gives no [one-way function](cryptography.llms.md#def-one-way-function) from which to build a cipher.

# 7 Exercises

> **NOTE:**
>
> **Exercise 1 (An algorithm that is slow after many zeros)** An [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ takes $2^k$ steps on an input that starts with exactly $k$ zeros. Its input $X_n$ is a [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).
>
> Show that $A$ takes [polynomial time on average](#def-average-polynomial-time).

> **NOTE:**
>
> *Solution 1*.
>
> Let $s > 1$, and let $j$ be the smallest [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) with $2^j \ge s$. The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) takes at least $s$ steps if and only if the input starts with at least $j$ zeros. For $j \le n$, that has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-j}$, and for larger $j$ it is impossible. In both cases,
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(t_A(X_n) \ge s\right)\mathclose{}} &\le 2^{-j} \\
> &\le \frac{1}{s}.
> \end{aligned}
> \tag{25}$$
>
> For $s \le 1$, the right side is at least $1$. So [Definition 2](#def-average-polynomial-time) holds with $p(n) = 1$ and $\varepsilon= 1$.

> **NOTE:**
>
> **Exercise 2 (Bounding the mean of a small power)** Let $A$ take [polynomial time on average](#def-average-polynomial-time) with the polynomial $p$ and the constant $\varepsilon$, and let $Z = t_A(X_n)^{\varepsilon/ 2}$. The [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of a variable that is never negative is the integral of its tail [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} = \int_0^\infty {\Pr\mathopen{}\left(Z \ge u\right)\mathclose{}} \, du.
> \tag{26}$$
>
> Show that ${\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}}$ is at most $1 + p(n)$.

> **NOTE:**
>
> *Solution 2*. For the variable $Z$ in [Exercise 2](#exr-power-mean), $Z \ge u$ if and only if $t_A(X_n) \ge u^{2 / \varepsilon}$. [Definition 2](#def-average-polynomial-time) bounds the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Z \ge u\right)\mathclose{}} &\le \frac{p(n)}{\mathopen{}\left(u^{2 / \varepsilon}\right)\mathclose{}^\varepsilon} \\
> &= \frac{p(n)}{u^2}.
> \end{aligned}
> \tag{27}$$
>
> Split the integral in [Equation 26](#eq-tail-integral) at $u = 1$. Up to $1$ the probability is at most $1$, and after $1$ the bound applies:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Z\right]\mathclose{}} &\le \int_0^1 1 \, du + \int_1^\infty \frac{p(n)}{u^2} \, du \\
> &= 1 + p(n).
> \end{aligned}
> \tag{28}$$

> **NOTE:**
>
> **Corollary 1 (Polynomial time on average keeps the mean of a small power small)** If $A$ takes [polynomial time on average](#def-average-polynomial-time) with the polynomial $p$ and the constant $\varepsilon$, then the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) value of $t_A(X_n)^{\varepsilon/ 2}$ is at most a polynomial:
>
> $${\mathbb{E}\mathopen{}\left[t_A(X_n)^{\varepsilon/ 2}\right]\mathclose{}} \le 1 + p(n)
> \tag{29}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 2.2.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. This result is the solution to [Exercise 2](#exr-power-mean), which starts from the bound in [Definition 2](#def-average-polynomial-time). It is a converse of [Proposition 2](#prp-mean-of-power).

> **NOTE:**
>
> **Example 14 (The mean of a square root stays bounded while the mean grows)** The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ of [Exercise 1](#exr-leading-zeros) takes $2^k$ steps on an input that starts with exactly $k$ zeros, and [Solution 1](#sol-leading-zeros) gives $p(n) = 1$ and $\varepsilon= 1$ for it. So the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) value of the square root of its number of steps is at most $2$, by [Equation 29](#eq-power-mean). [Table 3](#tbl-power-mean) compares it with the expected number of steps.
>
> | input length $n$ | 1 | 4 | 16 | 64 |
> |:---|---:|---:|---:|---:|
> | ${\mathbb{E}\mathopen{}\left[t_A(X_n)\right]\mathclose{}}$ | 1.50 | 3.00 | 9.00 | 33.00 |
> | ${\mathbb{E}\mathopen{}\left[\sqrt{t_A(X_n)}\right]\mathclose{}}$ | 1.21 | 1.53 | 1.70 | 1.71 |
>
> Table 3: Mean number of steps and mean of its square root, rounded to two decimals.
>
> The first row is $1 + n / 2$, which has no constant bound.

> **NOTE:**
>
> **Proposition 4 (Polynomial time on average is equivalent to a linear mean of some power)** Let $A$ [decide](models-of-computation.llms.md#def-tm-computes) $L$ for the [distributional problem](#def-distributional-problem) $(L, D)$. Let $t_A(X_n)$ be its number of steps on the random input $X_n$. Then $A$ takes [polynomial time on average](#def-average-polynomial-time) if and only if some power of $t_A(X_n)$ grows at most linearly on average. In symbols, for some constants $\gamma > 0$ and $C$,
>
> $${\mathbb{E}\mathopen{}\left[t_A(X_n)^\gamma\right]\mathclose{}} \le C n \quad \text{for every } n.
> \tag{30}$$
>
> This condition is the definition of Levin ([1986](#ref-levin1986average)) for a sequence of [distributions](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) (adapted from [Bogdanov and Trevisan 2006, sec. 2.2.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. **From the linear mean.** If [Equation 30](#eq-levin-definition) holds, then [Proposition 2](#prp-mean-of-power) applies with the exponent $\gamma$ and the polynomial $p(n) = C n$.
>
> **To the linear mean.** Let [Definition 2](#def-average-polynomial-time) hold with the constant $\varepsilon$ and a polynomial that is at most $C n^k$, where $k \ge 1$. Let $\gamma = \varepsilon/ (2 k)$. For $u > 0$, the definition bounds the tail of $t_A(X_n)^\gamma$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(t_A(X_n)^\gamma \ge u\right)\mathclose{}}
> &= {\Pr\mathopen{}\left(t_A(X_n) \ge u^{1 / \gamma}\right)\mathclose{}} \\
> &\le \frac{C n^k}{u^{2 k}}.
> \end{aligned}
> \tag{31}$$
>
> Split the integral in [Equation 26](#eq-tail-integral) at $u = n$. Up to $n$, the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is at most $1$, and after $n$ the bound applies:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[t_A(X_n)^\gamma\right]\mathclose{}}
> &\le n + \int_n^\infty \frac{C n^k}{u^{2 k}} \, du &&\text{(split)} \\
> &= n + \frac{C n^{1 - k}}{2 k - 1} &&\text{(integrate)} \\
> &\le n + C. &&\text{(bound)}
> \end{aligned}
> \tag{32}$$
>
> The last step uses $k \ge 1$ and $n \ge 1$. For the same reason, $n + C$ is at most $(1 + C) n$.

> **NOTE:**
>
> **Example 15 (Cubic time has a linear mean of its cube root)** Suppose that an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ takes $n^3$ steps on every input of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Its [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of steps is $n^3$, which no constant multiple of $n$ bounds. With $\gamma = 1/3$, the mean of the power is linear:
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[t_A(X_n)^{1/3}\right]\mathclose{}} &= \mathopen{}\left(n^3\right)\mathclose{}^{1/3} \\
> &= n.
> \end{aligned}
> \tag{33}$$
>
> So [Equation 30](#eq-levin-definition) holds with $C = 1$.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 18](#ref-arora2009computational)): [distributional problems](average-case-complexity.llms.md#def-distributional-problem), the [class distNP](average-case-complexity.llms.md#def-dist-np), and [Impagliazzo’s five worlds](average-case-complexity.llms.md#rem-five-worlds). A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).
> - Bogdanov and Trevisan ([2006](#ref-bogdanov2006average)): a survey with the definitions on this page, [randomized algorithms](randomized-computation.llms.md#def-probabilistic-turing-machine) that are fast on average, and the links to [one-way functions](cryptography.llms.md#def-one-way-function) and [hardness amplification](hardness-amplification.llms.md#thm-yao-xor).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Bogdanov, Andrej, and Luca Trevisan. 2006. “Average-Case Complexity.” *Foundations and Trends in Theoretical Computer Science* 2 (1): 1–106. <https://doi.org/10.1561/0400000004>.

Impagliazzo, Russell. 1995. “A Personal View of Average-Case Complexity.” *Proceedings of Structure in Complexity Theory. Tenth Annual IEEE Conference*, 134–47. <https://doi.org/10.1109/SCT.1995.514853>.

Levin, Leonid A. 1986. “Average Case Complete Problems.” *SIAM Journal on Computing* 15 (1): 285–86. <https://doi.org/10.1137/0215020>.

Wikipedia contributors. 2026. *Average-Case Complexity — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Average-case_complexity>.

Back to top
