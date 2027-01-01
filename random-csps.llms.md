# Random constraint satisfaction problems

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 21:47:25 (PST)

Draw the clauses of a [formula](reductions.llms.md#def-sat) at random. With few clauses it almost surely has a solution, and with many it almost surely has none. The change happens near [the satisfiability threshold](#def-satisfiability-threshold). Not far above it, [proving that a formula has no solution](#def-refutation-algorithm) seems to be hard, and [that hardness limits how well problems can be approximated](#thm-feige-approximation).

# 1 Random formulas

> **NOTE:**
>
> **Definition 1 (Solution of a formula)** Let $\phi$ be a [formula](reductions.llms.md#def-sat) with the variables $x_1, \dots, x_n$. The value $1$ stands for true, and $0$ stands for false. A **solution of a formula** $\phi$ is an assignment $u$ in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ of values to its variables that makes $\phi$ true:
>
> $$\phi(u) = 1.
> \tag{1}$$

> **NOTE:**
>
> **Example 1 (Half of the assignments solve a formula with two clauses)** [Table 1](#tbl-formula-solution) lists the assignments of this [formula](reductions.llms.md#def-sat) with three variables:
>
> $$\phi = (x_1 \operatorname{OR}x_2) \text{ AND } (\text{NOT } x_1 \operatorname{OR}x_3)
> \tag{2}$$
>
> | $x_1$ | $x_2$ | $x_3$ | First clause | Second clause | Solution |
> |:-----:|:-----:|:-----:|:------------:|:-------------:|:--------:|
> |  $0$  |  $0$  |  $0$  |    false     |     true      |    no    |
> |  $0$  |  $0$  |  $1$  |    false     |     true      |    no    |
> |  $0$  |  $1$  |  $0$  |     true     |     true      |   yes    |
> |  $0$  |  $1$  |  $1$  |     true     |     true      |   yes    |
> |  $1$  |  $0$  |  $0$  |     true     |     false     |    no    |
> |  $1$  |  $0$  |  $1$  |     true     |     true      |   yes    |
> |  $1$  |  $1$  |  $0$  |     true     |     false     |    no    |
> |  $1$  |  $1$  |  $1$  |     true     |     true      |   yes    |
>
> Table 1: The eight assignments of the [formula](reductions.llms.md#def-sat) in [Equation 2](#eq-exm-formula-solution), of which four are [solutions](#def-formula-solution).

> **NOTE:**
>
> **Definition 2 (Random 3-CNF formula)** Let $m$ and $n$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), with $n$ at least $3$. A **random 3-CNF formula** $F_{n, m}$ is an AND of $m$ clauses on $n$ variables, drawn [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt). Each clause is [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) on the clauses with three different variables:
>
> $${\Pr\mathopen{}\left(\text{a clause is } c\right)\mathclose{}} = \frac{1}{8 {\binom{n}{3}}}
> \quad \text{for each such clause } c
> \tag{3}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 8.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> **Example 2 (Each clause removes about one eighth of the solutions)** A [solution](#def-formula-solution) of a [3-CNF formula](hardness-of-approximation.llms.md#def-three-cnf-formula) makes every clause true. A clause such as “$x_1$ or not $x_4$ or $x_7$” is false for one of the eight choices of its three values. So it removes the assignments with that choice. [Figure 1](#fig-random-three-cnf) adds the clauses of a [random 3-CNF formula](#def-random-three-cnf) one at a time.
>
> Show code
>
> ``` downlit
> set.seed(3)
>
> solutions_left <- function(variables, clauses) {
>   alive <- seq_len(2^variables) - 1L
>   counts <- integer(clauses)
>   for (j in seq_len(clauses)) {
>     positions <- 2^(sample.int(variables, 3) - 1)
>     mask <- sum(positions)
>     forbidden <- sum(positions * sample(0:1, 3, replace = TRUE))
>     alive <- alive[bitwAnd(alive, mask) != forbidden]
>     counts[j] <- length(alive)
>   }
>   counts
> }
>
> runs <- tidyr::expand_grid(
>   run = c("1", "2", "3"), clauses = seq_len(130)
> )
> runs$solutions <- c(replicate(3, solutions_left(16, 130)))
>
> ggplot2::ggplot(
>   dplyr::filter(runs, solutions > 0),
>   ggplot2::aes(clauses, solutions, color = run, linetype = run)
> ) +
>   ggplot2::geom_line() +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(
>     x = "number of clauses", y = "solutions left", color = "formula",
>     linetype = "formula"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Three lines start near 57 thousand solutions. On a logarithmic axis they fall together, almost straight at first. They spread out below about 1000 solutions and end at different numbers of clauses.](random-csps_files/figure-html/fig-random-three-cnf-1.png)](random-csps_files/figure-html/fig-random-three-cnf-1.png "Figure 1: Solutions left after each clause, for three random formulas on 16 variables. A line ends where no solution is left.")
>
> Figure 1: Solutions left after each clause, for three random formulas on 16 variables. A line ends where no solution is left.

> **NOTE:**
>
> **Theorem 1 (A random formula with many clauses has no solution)** Let $N$ be the number of [solutions](#def-formula-solution) of the [random 3-CNF formula](#def-random-three-cnf) $F_{n, m}$, and let $\alpha = m / n$ be its ratio of clauses to variables. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}}$ of a solution is at most the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of solutions:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} &\le {\mathbb{E}\mathopen{}\left[N\right]\mathclose{}} && \text{(Markov)} \\
> &= 2^n \mathopen{}\left(\frac{7}{8}\right)\mathclose{}^m && \text{(add)} \\
> &= 2^{\mathopen{}\left(1 - \alpha \log_2 (8/7)\right)\mathclose{} n}. && \text{(rewrite)}
> \end{aligned}
> \tag{4}$$
>
> For a constant ratio $\alpha$ above $1 / \log_2 (8/7)$, which is about $5.19$, this bound tends to $0$ as $n$ grows.

> **NOTE:**
>
> *Proof*. [Markov’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-markov) gives the first row of [Equation 4](#eq-first-moment).
>
> Fix one of the $2^n$ assignments. A random clause is false for it with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/8$, because the signs of the three variables are fair coins. The $m$ clauses are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so all of them are true with probability $(7/8)^m$. By [linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation), the sum of these probabilities over all assignments is ${\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}$. For the last row, $7/8 = 2^{-\log_2 (8/7)}$ and $m = \alpha n$.

> **NOTE:**
>
> **Example 3 (One hundred variables)**  
>
> Let $n = 100$. A [random 3-CNF formula](#def-random-three-cnf) with $600$ clauses rarely has a [solution](#def-formula-solution):
>
> $${\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} \le 2^{100} \mathopen{}\left(\frac{7}{8}\right)\mathclose{}^{600}.
> \tag{5}$$
>
> The bound is about $0.00002$. With $500$ clauses, the same expression gives about $13$. A bound above $1$ says nothing about a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability).

# 2 The satisfiability threshold

> **NOTE:**
>
> **Definition 3 (Satisfiability threshold)** A number $r$ is the **satisfiability threshold** of [random 3-CNF formulas](#def-random-three-cnf) if a ratio below it almost surely leaves a [solution](#def-formula-solution), and a ratio above it almost surely leaves none. In symbols, for every positive $\varepsilon$ below $r$:
>
> $$\begin{aligned}
> \lim_{n \to \infty} {\Pr\mathopen{}\left(F_{n, {\mathopen{}\left\lceil(r - \varepsilon) n\right\rceil\mathclose{}}} \text{ has a solution}\right)\mathclose{}} &= 1, \\
> \lim_{n \to \infty} {\Pr\mathopen{}\left(F_{n, {\mathopen{}\left\lceil(r + \varepsilon) n\right\rceil\mathclose{}}} \text{ has a solution}\right)\mathclose{}} &= 0
> \end{aligned}
> \tag{6}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 8.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> **Example 4 (The drop gets steeper as formulas grow)** [Figure 2](#fig-satisfiability-threshold) shows the share of [random 3-CNF formulas](#def-random-three-cnf) that have a [solution](#def-formula-solution). Each curve falls from $1$ to $0$, and the curve for more variables falls faster. A [satisfiability threshold](#def-satisfiability-threshold) would turn the limit of the curves into a single step.
>
> Show code
>
> ``` downlit
> set.seed(4)
>
> # solutions_left() is defined with the first figure of this page
> # nolint start: object_usage_linter.
> satisfiable_share <- function(variables, formulas = 300) {
>   clauses <- 9 * variables
>   counts <- replicate(formulas, solutions_left(variables, clauses))
>   tibble::tibble(
>     ratio = seq_len(clauses) / variables,
>     share = rowMeans(counts > 0),
>     variables = factor(variables)
>   )
> }
>
> # nolint end
>
> shares <- purrr::map(c(6, 12, 18), satisfiable_share) |>
>   dplyr::bind_rows() |>
>   dplyr::filter(ratio >= 1)
>
> ggplot2::ggplot(
>   shares,
>   ggplot2::aes(ratio, share, color = variables, linetype = variables)
> ) +
>   ggplot2::geom_vline(xintercept = 4.267, linetype = "dashed") +
>   ggplot2::geom_line() +
>   ggplot2::labs(
>     x = "clauses per variable", y = "share with a solution"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Three falling curves, for 6, 12, and 18 variables, over 1 to 9 clauses per variable. All are near 1 up to ratio 3. The curve for 18 variables falls the most steeply and is near 0 at ratio 6. The curve for 6 variables is still above 0 at ratio 9.](random-csps_files/figure-html/fig-satisfiability-threshold-1.png)](random-csps_files/figure-html/fig-satisfiability-threshold-1.png "Figure 2: Share of 300 random formulas that have a solution. The dashed line is the threshold that physicists predict, 4.267.")
>
> Figure 2: Share of 300 random formulas that have a solution. The dashed line is the threshold that physicists predict, 4.267.

> **NOTE:**
>
> *Remark 1* (The threshold for three literals is still open). [Table 2](#tbl-satisfiability-threshold) lists what is known about the [satisfiability threshold](#def-satisfiability-threshold).
>
> | Clauses per variable | What is known |
> |:---|:---|
> | below $3.52$ | Almost surely, a solution exists. The proof studies a greedy [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) ([Kaporis et al. 2006](#ref-kaporis2006greedy)). |
> | near $4.267$ | A method from physics predicts this number, without a proof ([Mertens et al. 2006](#ref-mertens2006threshold)). |
> | above $4.49$ | Almost surely, no solution exists ([Dı́az et al. 2009](#ref-diaz2009satisfiability)). |
>
> Table 2: Results for [random 3-CNF formulas](#def-random-three-cnf).
>
> Friedgut ([1999](#ref-friedgut1999sharp)) proved that the drop gets arbitrarily steep, but the proof does not show that it settles at one place. For clauses with $k$ [literals](hardness-of-approximation.llms.md#def-three-cnf-formula) and a large enough $k$, Ding et al. ([2022](#ref-ding2022satisfiability)) proved that the threshold exists.

> **NOTE:**
>
> *Remark 2* (The mean overstates the number of solutions). At a ratio of $5$, the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of [solutions](#def-formula-solution) grows without bound, by [Equation 4](#eq-first-moment). Yet [Table 2](#tbl-satisfiability-threshold) says that almost every [random 3-CNF formula](#def-random-three-cnf) has none. A [formula](reductions.llms.md#def-sat) without a solution adds nothing to the mean. So the whole mean comes from the rare ones that have solutions, and a formula of this kind has more solutions on average than the mean says.

# 3 A threshold with a proof

> **NOTE:**
>
> **Definition 4 (Random linear system of bits)** Let $m$ and $n$ be [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). A **random linear system** is a list of $m$ equations in $n$ unknown [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) $x_1, \dots, x_n$. Equation $i$ sets an [exclusive or](circuits.llms.md#exm-xor-circuit) of some unknowns to a bit:
>
> $${a_{i 1}} x_1 \oplus \dots \oplus {a_{i n}} x_n = b_i.
> \tag{7}$$
>
> The bits ${a_{i j}}$ and $b_i$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) fair coins.

> **NOTE:**
>
> **Example 5 (Each equation removes about half of the solutions)**  
>
> A [random linear system](#def-random-linear-system) with two unknowns may start with the equation $x_1 \oplus x_2 = 1$. It removes two of the four assignments and leaves $01$ and $10$. The next equation may be $x_1 = 0$, which leaves $01$. If the third equation is $x_2 = 0$, no solution is left.

> **NOTE:**
>
> **Theorem 2 (Random linear systems have a threshold at one equation per unknown)** Let $N$ be the number of assignments that solve a [random linear system](#def-random-linear-system) with $m$ equations in $n$ unknowns. The [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}}$ that some assignment solves it is small when there are more equations than unknowns, and close to $1$ when there are fewer:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} &\le 2^{n - m}, \\
> {\Pr\mathopen{}\left(N = 0\right)\mathclose{}} &\le 2^{m - n}.
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> *Proof*. *The mean.* A fixed assignment solves an equation if and only if $b_i$ is the value of the left side. This event has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$, so it solves all $m$ equations with probability $2^{-m}$. There are $2^n$ assignments:
>
> $${\mathbb{E}\mathopen{}\left[N\right]\mathclose{}} = 2^{n - m}.
> \tag{9}$$
>
> [Markov’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-markov) gives the first row of [Equation 8](#eq-linear-threshold).
>
> *Two assignments.* Let $u$ and $v$ be different assignments in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, and let $u$ solve equation $i$. Then $v$ solves it as well if and only if the left side has the value $0$ at $u \oplus v$. Some [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit) $j$ of $u \oplus v$ is $1$, so the coin ${a_{i j}}$ gives this event the probability $1/2$, whatever the other coins show. Therefore both solve all $m$ equations with probability $4^{-m}$, the product of the two single probabilities. The indicators of two assignments are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).
>
> *The spread.* The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of a sum of pairwise independent indicators is the sum of their variances. Each of them is at most the mean of its indicator:
>
> $${\operatorname{Var}\mathopen{}\left(N\right)\mathclose{}} \le {\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}.
> \tag{10}$$
>
> If $N = 0$, then $N$ is ${\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}$ away from its mean. [Chebyshev’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-chebyshev) bounds the probability:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(N = 0\right)\mathclose{}} &\le \frac{{\operatorname{Var}\mathopen{}\left(N\right)\mathclose{}}}{{\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}^2} \\
> &\le \frac{1}{{\mathbb{E}\mathopen{}\left[N\right]\mathclose{}}}.
> \end{aligned}
> \tag{11}$$
>
> By [Equation 9](#eq-linear-mean), the last bound is $2^{m - n}$.

> **NOTE:**
>
> **Example 6 (The step is already sharp for forty unknowns)** [Figure 3](#fig-linear-threshold) shows the exact [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that a [random linear system](#def-random-linear-system) has a solution. The computation adds the equations one at a time. If the earlier equations fix the left side of the new one, the new one contradicts them with probability $1/2$. Otherwise the system stays solvable.
>
> Show code
>
> ``` downlit
> solvable_share <- function(unknowns) {
>   # entry r + 1 is the probability of a solvable system of rank r
>   by_rank <- c(1, rep(0, unknowns))
>   already_fixed <- 2^(seq(0, unknowns) - unknowns)
>   shares <- numeric(2 * unknowns)
>   for (j in seq_along(shares)) {
>     raised <- c(0, (by_rank * (1 - already_fixed))[seq_len(unknowns)])
>     by_rank <- by_rank * already_fixed / 2 + raised
>     shares[j] <- sum(by_rank)
>   }
>   tibble::tibble(
>     ratio = seq(0, 2 * unknowns) / unknowns,
>     share = c(1, shares),
>     unknowns = factor(unknowns)
>   )
> }
>
> linear_shares <- purrr::map(c(5, 10, 40), solvable_share) |>
>   dplyr::bind_rows()
>
> ggplot2::ggplot(
>   linear_shares,
>   ggplot2::aes(ratio, share, color = unknowns, linetype = unknowns)
> ) +
>   ggplot2::geom_line() +
>   ggplot2::labs(
>     x = "equations per unknown", y = "probability of a solution"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Three falling curves, for 5, 10, and 40 unknowns, over 0 to 2 equations per unknown. All pass 0.6 at one equation per unknown. The curve for 40 unknowns is almost a vertical step there, and the curve for 5 unknowns falls gradually.](random-csps_files/figure-html/fig-linear-threshold-1.png)](random-csps_files/figure-html/fig-linear-threshold-1.png "Figure 3: Exact probability that a random linear system has a solution.")
>
> Figure 3: Exact probability that a random linear system has a solution.

# 4 Proofs that no solution exists

> **NOTE:**
>
> **Definition 5 (Refutation algorithm)** Let $m(n)$ be a number of clauses for each $n$. An [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $R$ answers “no solution” or “unknown” on every [3-CNF formula](hardness-of-approximation.llms.md#def-three-cnf-formula). It is a **refutation algorithm** for $m(n)$ clauses if it [runs in polynomial time](p-and-np.llms.md#def-runs-in-time) and has these properties:
>
> - $R$ is never wrong: if $R$ answers “no solution”, then the formula has no [solution](#def-formula-solution).
> - $R$ is rarely silent: it settles almost every [random 3-CNF formula](#def-random-three-cnf):
>
> $$\lim_{n \to \infty} {\Pr\mathopen{}\left(R(F_{n, m(n)}) = \text{no solution}\right)\mathclose{}} = 1
> \tag{12}$$
>
> (adapted from [Feige 2002](#ref-feige2002relations)).

> **NOTE:**
>
> **Example 7 (Eight clauses on the same three variables settle a formula)**  
>
> Let $R$ look for all eight clauses on $x_1$, $x_2$, and $x_3$, and answer “no solution” if it finds them. [Every assignment makes one of the eight false](hardness-of-approximation.llms.md#exm-eight-clauses), so $R$ is never wrong.
>
> Now draw a [random 3-CNF formula](#def-random-three-cnf) with $n^4$ clauses. Each of them is a given clause with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $3 / (4 n^3)$, by [Equation 3](#eq-random-three-cnf). Therefore some clause of the eight is missing with probability at most
>
> $$8 \mathopen{}\left(1 - \frac{3}{4 n^3}\right)\mathclose{}^{n^4} \le 8 \text{e}^{-3n/4}.
> \tag{13}$$
>
> So $R$ is a [refutation algorithm](#def-refutation-algorithm) for $n^4$ clauses. This number is far more than the clauses that [make a solution unlikely](#thm-first-moment).

> **NOTE:**
>
> **Theorem 3 (Formulas with two literals per clause are solved in polynomial time)** Let 2SAT be the set of [formulas](reductions.llms.md#def-sat) that are an AND of clauses with at most two [literals](hardness-of-approximation.llms.md#def-three-cnf-formula) and that have a [solution](#def-formula-solution). The problem 2SAT is in [the class P](p-and-np.llms.md#def-class-p):
>
> $$\text{2SAT} \in \mathrm{P}.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. A *trial* of a [literal](hardness-of-approximation.llms.md#def-three-cnf-formula) sets it to true. Then it removes each clause that is true, and removes each literal that is false. If a clause has one literal left, the trial sets that literal to true as well, and goes on. The trial fails if a clause has no literal left.
>
> The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) picks a literal, and tries it and its negation. If both trials fail, it rejects. Otherwise it keeps the values of a trial that did not fail, and goes on with the clauses that remain. It accepts when no clause remains. A clause that has one literal from the start is handled first. Its literal must be true, so the algorithm rejects if the trial of this literal fails. It also rejects if some clause has no literal from the start.
>
> *Correct.* The values that a trial sets after the first one are forced. So if both trials fail, there is no [solution](#def-formula-solution). If a trial does not fail, then no clause that remains has lost a literal, because a clause that loses one of two literals is made true at once. So the remaining clauses are some of the clauses from before the trial. If the [formula](reductions.llms.md#def-sat) had a solution before the trial, the remaining clauses have one too.
>
> *Fast.* Each trial takes [polynomial time](p-and-np.llms.md#def-runs-in-time), and each kept trial sets at least one variable.

> **NOTE:**
>
> **Example 8 (One trial fails and the other succeeds)** Take this [formula](reductions.llms.md#def-sat) with three clauses:
>
> $$(x_1 \operatorname{OR}x_2) \text{ AND } (\text{NOT } x_1 \operatorname{OR}x_3) \text{ AND } (\text{NOT } x_1 \operatorname{OR}\text{NOT } x_3)
> \tag{15}$$
>
> - The trial of $x_1$ removes the first clause. The second clause has only $x_3$ left, so $x_3$ is set to true. Then the third clause has no [literal](hardness-of-approximation.llms.md#def-three-cnf-formula) left, and the trial fails.
> - The trial of NOT $x_1$ removes the last two clauses. The first clause has only $x_2$ left, so $x_2$ is set to true, and no clause remains.
>
> The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) of [Theorem 3](#thm-two-literals) keeps the second trial and accepts. The formula is true when $x_1$ is false and $x_2$ is true, whatever the value of $x_3$.

> **NOTE:**
>
> **Theorem 4 (Random formulas with quadratically many clauses can be refuted)** Some [refutation algorithm](#def-refutation-algorithm) $R$ handles [random 3-CNF formulas](#def-random-three-cnf) with $3 n^2$ clauses. It is rarely silent:
>
> $${\Pr\mathopen{}\left(R(F_{n, 3n^2}) = \text{unknown}\right)\mathclose{}} \le \frac{4}{n} + \mathopen{}\left(\frac{27}{32}\right)\mathclose{}^n
> \tag{16}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 8.1.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. *The method.* Set $x_1$ to true. Take the clauses that contain “not $x_1$”, and remove this [literal](hardness-of-approximation.llms.md#def-three-cnf-formula) from them. What is left is a [formula](reductions.llms.md#def-sat) $G$ with two literals per clause. Setting $x_1$ to false gives a formula $G'$ in the same way. Every [solution](#def-formula-solution) of the given formula solves $G$ or $G'$. So $R$ answers “no solution” if the [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) of [Theorem 3](#thm-two-literals) rejects both.
>
> *Enough clauses.* Let $G$ have $M$ clauses. A random clause contains “not $x_1$” with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3 / (2n)$: it contains $x_1$ or “not $x_1$” with probability $3 / n$, and a fair coin sets the sign. So $M$ is a sum of $3n^2$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) indicators with mean $4.5 n$ and [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) at most $4.5 n$. [Chebyshev’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-chebyshev) shows that $M$ is rarely below $3n$:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M < 3n\right)\mathclose{}} &\le \frac{4.5 n}{(1.5 n)^2} \\
> &= \frac{2}{n}.
> \end{aligned}
> \tag{17}$$
>
> *No solution.* Given $M$, the clauses of $G$ are independent and [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) on the clauses with two of the other $n - 1$ variables. Each is false for a fixed assignment with probability $1/4$. As in the proof of [Theorem 1](#thm-first-moment), for $M \ge 3n$ the formula $G$ has a solution with probability at most
>
> $$2^{n - 1} \mathopen{}\left(\frac{3}{4}\right)\mathclose{}^{3n} = \frac{1}{2} \mathopen{}\left(\frac{27}{32}\right)\mathclose{}^n.
> \tag{18}$$
>
> The formula $G'$ has the same [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution). Adding [Equation 17](#eq-refute-enough) and [Equation 18](#eq-refute-no-solution), twice each, gives [Equation 16](#eq-refute-quadratic).

> **NOTE:**
>
> **Example 9 (Thirty thousand clauses on one hundred variables)** Let $n = 100$, so the [random 3-CNF formula](#def-random-three-cnf) has $3 n^2 = 30\,000$ clauses. The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $R$ of [Theorem 4](#thm-refute-quadratic) rarely answers “unknown”:
>
> $${\Pr\mathopen{}\left(R(F_{100, 30\,000}) = \text{unknown}\right)\mathclose{}} \le \frac{4}{100} + \mathopen{}\left(\frac{27}{32}\right)\mathclose{}^{100}
> \tag{19}$$
>
> This bound on the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) is about $0.04$. The search for eight clauses in [Example 7](#exm-refutation-algorithm) needs $n^4$ clauses, which is one hundred million.

> **NOTE:**
>
> *Remark 3* (Refutation seems to need many more clauses than the threshold). Almost no [random 3-CNF formula](#def-random-three-cnf) with more than $4.49 n$ clauses has a [solution](#def-formula-solution). But a [refutation algorithm](#def-refutation-algorithm) must be sure, and the best ones known need somewhat more than $n^{3/2}$ clauses ([Bogdanov and Trevisan 2006, sec. 8.1.1](#ref-bogdanov2006average)). [Figure 4](#fig-refutation-gap) shows the gap.
>
> Show code
>
> ``` downlit
> sizes <- tibble::tibble(variables = 10^seq(2, 6, by = 0.1))
> curves <- tidyr::expand_grid(
>   sizes, bound = c("3 n^2", "n^1.5", "4.49 n")
> ) |>
>   dplyr::mutate(
>     bound = factor(bound, levels = unique(bound)),
>     clauses = dplyr::case_when(
>       bound == "3 n^2" ~ 3 * variables^2,
>       bound == "n^1.5" ~ variables^1.5,
>       bound == "4.49 n" ~ 4.49 * variables
>     )
>   )
>
> ggplot2::ggplot(curves, ggplot2::aes(variables)) +
>   ggplot2::geom_ribbon(
>     data = sizes, fill = "gray85",
>     ggplot2::aes(ymin = 4.49 * variables, ymax = variables^1.5)
>   ) +
>   ggplot2::geom_line(ggplot2::aes(y = clauses, linetype = bound)) +
>   ggplot2::scale_x_log10() +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(
>     x = "number of variables, n", y = "number of clauses",
>     linetype = NULL
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Three straight lines on logarithmic axes, for 100 to one million variables. The steepest is 3 n squared, then n to the power 1.5, then 4.49 n. The region between the lower two is shaded and widens to the right.](random-csps_files/figure-html/fig-refutation-gap-1.png)](random-csps_files/figure-html/fig-refutation-gap-1.png "Figure 4: Numbers of clauses that matter for refutation. In the shaded region almost no formula has a solution, but no fast algorithm is known that proves it.")
>
> Figure 4: Numbers of clauses that matter for refutation. In the shaded region almost no formula has a solution, but no fast algorithm is known that proves it.

# 5 Random formulas and approximation

> **NOTE:**
>
> **Proposition 1 (Many random clauses keep the value near seven eighths)** Let $\varepsilon$ be a positive number. The [value](hardness-of-approximation.llms.md#def-constraint-system-value) of the [random 3-CNF formula](#def-random-three-cnf) $F_{n, m}$ is rarely much above seven eighths:
>
> $${\Pr\mathopen{}\left(\text{val}(F_{n, m}) \ge \frac{7}{8} + \varepsilon\right)\mathclose{}} \le 2^n \text{e}^{-2 \varepsilon^2 m}.
> \tag{20}$$
>
> For $m \ge n / \varepsilon^2$, this bound tends to $0$ as $n$ grows.

> **NOTE:**
>
> *Proof*. For a fixed assignment, each clause is true with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $7/8$, [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) of the others. [Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-hoeffding) bounds the probability that the share of true clauses is $7/8 + \varepsilon$ or more by $\text{e}^{-2 \varepsilon^2 m}$. The [value](hardness-of-approximation.llms.md#def-constraint-system-value) is the largest share over the $2^n$ assignments, so the sum of their bounds gives [Equation 20](#eq-random-value). For $m \ge n / \varepsilon^2$, the sum is at most $\mathopen{}\left(2 \text{e}^{-2}\right)\mathclose{}^n$. This bound tends to $0$, because $2 \text{e}^{-2}$ is about $0.27$.

> **NOTE:**
>
> **Example 10 (One hundred clauses per variable)** Let $\varepsilon= 0.1$ and $n = 1000$, and draw $n / \varepsilon^2$ clauses, so that $m = 100\,000$. The bound in [Proposition 1](#prp-random-value) is
>
> $$2^{1000} \text{e}^{-2 \cdot 0.1^2 \cdot 100\,000} = 2^{1000} \text{e}^{-2000}.
> \tag{21}$$
>
> This number is about $10^{-568}$. So almost surely no assignment makes $97.5$ percent of the clauses true. A random assignment already makes [seven eighths of them true on average](hardness-of-approximation.llms.md#prp-random-assignment), which is $87.5$ percent.

> **NOTE:**
>
> **Definition 6 (Feige’s hypothesis)** **Feige’s hypothesis** is the unproved statement that for every constant $c > 0$ no [refutation algorithm](#def-refutation-algorithm) exists for ${\mathopen{}\left\lceil c n\right\rceil\mathclose{}}$ clauses. This definition is a form of the hypothesis in Feige ([2002](#ref-feige2002relations)).

> **NOTE:**
>
> **Theorem 5 (Feige’s hypothesis makes seven eighths the limit of approximation)** Suppose that [Feige’s hypothesis](#def-feige-hypothesis) is true, and let $\varepsilon$ be a positive number below $1/8$. Then no [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) that [runs in polynomial time](p-and-np.llms.md#def-runs-in-time) tells these two kinds of [3-CNF formulas](hardness-of-approximation.llms.md#def-three-cnf-formula) apart:
>
> $$\begin{aligned}
> \text{val}(\phi) &= 1, \\
> \text{val}(\phi) &< \frac{7}{8} + \varepsilon.
> \end{aligned}
> \tag{22}$$
>
> It cannot accept every formula of the first kind and reject every formula of the second kind. This theorem is adapted from Feige ([2002](#ref-feige2002relations)).

> **NOTE:**
>
> *Proof*. Suppose that an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ does so. Let $c \ge 1 / \varepsilon^2$ be a constant. Let $R$ answer “no solution” when $A$ rejects, and “unknown” when $A$ accepts.
>
> - $R$ is never wrong: a [3-CNF formula](hardness-of-approximation.llms.md#def-three-cnf-formula) with a [solution](#def-formula-solution) has [value](hardness-of-approximation.llms.md#def-constraint-system-value) $1$, so $A$ accepts it.
> - $R$ is rarely silent: [Proposition 1](#prp-random-value) puts the value of a [random 3-CNF formula](#def-random-three-cnf) with ${\mathopen{}\left\lceil c n\right\rceil\mathclose{}}$ clauses below $7/8 + \varepsilon$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) tending to $1$, and then $A$ rejects it.
>
> So $R$ is a [refutation algorithm](#def-refutation-algorithm) for ${\mathopen{}\left\lceil c n\right\rceil\mathclose{}}$ clauses, against the hypothesis.

> **NOTE:**
>
> **Example 11 (An approximation with ratio nine tenths)** Suppose that some [polynomial-time](p-and-np.llms.md#def-runs-in-time) [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) found, for every [3-CNF formula](hardness-of-approximation.llms.md#def-three-cnf-formula) $\phi$, an assignment whose share of true clauses is at least nine tenths of the [value](hardness-of-approximation.llms.md#def-constraint-system-value) $\text{val}(\phi)$. Accept $\phi$ if this share is at least $0.9$:
>
> - If $\text{val}(\phi) = 1$, the share is at least $0.9$, so $\phi$ is accepted.
> - If $\text{val}(\phi) < 0.9$, no assignment reaches that share, so $\phi$ is rejected.
>
> These two cases are the two kinds of formulas in [Theorem 5](#thm-feige-approximation) with $\varepsilon= 0.025$, for which the limit is
>
> $$\frac{7}{8} + 0.025 = 0.9.
> \tag{23}$$
>
> So under [Feige’s hypothesis](#def-feige-hypothesis) this algorithm does not exist.

> **NOTE:**
>
> *Remark 4* (A hypothesis about random inputs reaches further). For [3-CNF formulas](hardness-of-approximation.llms.md#def-three-cnf-formula), [the assumption that P differs from NP already gives the same limit](hardness-of-approximation.llms.md#rem-seven-eighths-threshold). [Feige’s hypothesis](#def-feige-hypothesis) is a stronger assumption, and it gives new results. Feige ([2002](#ref-feige2002relations)) used it to show that several problems on [graphs](https://morrison-lab.github.io/dsc/chapters/graphs.html#def-simple-graph) are hard to approximate, which nobody has derived from P differing from NP (see also [Bogdanov and Trevisan 2006, sec. 8.1.2](#ref-bogdanov2006average)).

# 6 Exercises

> **NOTE:**
>
> **Exercise 1 (Longer clauses allow more of them)** Let $k$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $n \ge k$. A random [formula](reductions.llms.md#def-sat) has $m = \alpha n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) clauses, each [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) on the clauses with $k$ different variables out of $n$. Let $N$ be the number of its [solutions](#def-formula-solution).
>
> Show that ${\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}}$ is at most $\text{e}^{-\mathopen{}\left(\alpha 2^{-k} - {\ln\mathopen{}\left(2\right)\mathclose{}}\right)\mathclose{} n}$.

> **NOTE:**
>
> *Solution 1*. For the [formula](reductions.llms.md#def-sat) in [Exercise 1](#exr-long-clauses), a fixed assignment makes a random clause false with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-k}$. As in the proof of [Theorem 1](#thm-first-moment), the [expected](https://morrison-lab.github.io/pds/expectation.html#def-expectation) number of [solutions](#def-formula-solution) bounds the probability of one:
>
> $${\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} \le 2^n \mathopen{}\left(1 - 2^{-k}\right)\mathclose{}^{\alpha n}.
> \tag{24}$$
>
> Use $1 - u \le \text{e}^{-u}$ with $u = 2^{-k}$, and $2 = \text{e}^{{\ln\mathopen{}\left(2\right)\mathclose{}}}$:
>
> $$\begin{aligned}
> 2^n \mathopen{}\left(1 - 2^{-k}\right)\mathclose{}^{\alpha n} &\le \text{e}^{n {\ln\mathopen{}\left(2\right)\mathclose{}}} \text{e}^{-\alpha n 2^{-k}} \\
> &= \text{e}^{-\mathopen{}\left(\alpha 2^{-k} - {\ln\mathopen{}\left(2\right)\mathclose{}}\right)\mathclose{} n}.
> \end{aligned}
> \tag{25}$$

> **NOTE:**
>
> **Corollary 1 (Formulas with k literals per clause have no solution above some ratio)** Let $N$ be the number of [solutions](#def-formula-solution) of a random [formula](reductions.llms.md#def-sat) with $\alpha n$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) clauses, each [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) on the clauses with $k$ different variables out of $n$. For a constant ratio $\alpha$ above $2^k {\ln\mathopen{}\left(2\right)\mathclose{}}$, a solution is exponentially unlikely:
>
> $${\Pr\mathopen{}\left(N \ge 1\right)\mathclose{}} \le \text{e}^{-\mathopen{}\left(\alpha 2^{-k} - {\ln\mathopen{}\left(2\right)\mathclose{}}\right)\mathclose{} n}
> \tag{26}$$
>
> (adapted from [Bogdanov and Trevisan 2006, sec. 8.1](#ref-bogdanov2006average)).

> **NOTE:**
>
> *Proof*. This result is the solution to [Exercise 1](#exr-long-clauses), which follows the proof of [Theorem 1](#thm-first-moment).

> **NOTE:**
>
> **Example 12 (Twelve clauses per variable with four literals each)** Draw clauses with $k = 4$ [literals](hardness-of-approximation.llms.md#def-three-cnf-formula) each, twelve for each of $1000$ variables. The ratio of $12$ is above $2^4 {\ln\mathopen{}\left(2\right)\mathclose{}}$, which is about $11.1$. The exponent in [Corollary 1](#cor-long-clauses) is
>
> $$\mathopen{}\left(\frac{12}{16} - {\ln\mathopen{}\left(2\right)\mathclose{}}\right)\mathclose{} \cdot 1000 \approx 56.9,
> \tag{27}$$
>
> so a solution exists with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $\text{e}^{-56.9}$, which is about $10^{-25}$. With three literals per clause, the corollary starts at $2^3 {\ln\mathopen{}\left(2\right)\mathclose{}}$, which is about $5.5$ clauses per variable.

> **NOTE:**
>
> **Exercise 2 (As many equations as unknowns)** Take a [random linear system](#def-random-linear-system) with $n$ equations in $n$ unknowns. Exactly one assignment solves it if and only if the $n$ rows of its coefficients are [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent), where sums are [exclusive ors](circuits.llms.md#exm-xor-circuit).
>
> Find the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that exactly one assignment solves the system.

> **NOTE:**
>
> *Solution 2*. Let $N$ be the number of assignments that solve the system in [Exercise 2](#exr-square-system). Draw its rows one at a time. Suppose that $n - j$ rows are drawn and are [linearly independent](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-linearly-independent), for some $j$ from $1$ to $n$. Their [exclusive ors](circuits.llms.md#exm-xor-circuit) are $2^{n - j}$ of the $2^n$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of length $n$. The next row keeps the rows linearly independent if and only if it is none of these strings, which has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1 - 2^{-j}$. Multiply these probabilities for every $j$:
>
> $${\Pr\mathopen{}\left(N = 1\right)\mathclose{}} = \prod_{j=1}^{n} \mathopen{}\left(1 - 2^{-j}\right)\mathclose{}.
> \tag{28}$$

> **NOTE:**
>
> **Corollary 2 (One assignment solves a random square system with probability near 0.29)** Let $N$ be the number of assignments that solve a [random linear system](#def-random-linear-system) with $n$ equations in $n$ unknowns. Exactly one assignment solves it with a [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) ${\Pr\mathopen{}\left(N = 1\right)\mathclose{}}$ near $0.29$ for large $n$:
>
> $${\Pr\mathopen{}\left(N = 1\right)\mathclose{}} = \prod_{j=1}^{n} \mathopen{}\left(1 - 2^{-j}\right)\mathclose{}.
> \tag{29}$$

> **NOTE:**
>
> *Proof*. This result is the solution to [Exercise 2](#exr-square-system). It sharpens [Theorem 2](#thm-linear-threshold), whose bounds are both $1$ for $m = n$.

> **NOTE:**
>
> **Example 13 (Two equations in two unknowns)** For $n = 2$, [Corollary 2](#cor-square-system) gives
>
> $${\Pr\mathopen{}\left(N = 1\right)\mathclose{}} = \frac{1}{2} \cdot\frac{3}{4}.
> \tag{30}$$
>
> This number is $3/8$, or $6/16$. A count agrees: the first row can be any of the three rows other than $00$, and the second row any of the two that are neither $00$ nor the first row. So $6$ of the $16$ equally likely choices of the coefficients leave exactly one assignment that solves the system.

# Further reading

> **NOTE:**
>
> - Bogdanov and Trevisan ([2006, sec. 8.1](#ref-bogdanov2006average)): [random formulas](random-csps.llms.md#def-random-three-cnf), [algorithms that refute them](random-csps.llms.md#def-refutation-algorithm), and [Feige’s hypothesis](random-csps.llms.md#def-feige-hypothesis).

# References

Bogdanov, Andrej, and Luca Trevisan. 2006. “Average-Case Complexity.” *Foundations and Trends in Theoretical Computer Science* 2 (1): 1–106. <https://doi.org/10.1561/0400000004>.

Ding, Jian, Allan Sly, and Nike Sun. 2022. “Proof of the Satisfiability Conjecture for Large $k$.” *Annals of Mathematics* 196 (1): 1–388. <https://doi.org/10.4007/annals.2022.196.1.1>.

Dı́az, Josep, Lefteris Kirousis, Dieter Mitsche, and Xavier Pérez-Giménez. 2009. “On the Satisfiability Threshold of Formulas with Three Literals Per Clause.” *Theoretical Computer Science* 410 (30–32): 2920–34. <https://doi.org/10.1016/j.tcs.2009.02.020>.

Feige, Uriel. 2002. “Relations Between Average Case Complexity and Approximation Complexity.” *Proceedings of the Thirty-Fourth Annual ACM Symposium on Theory of Computing*, 534–43. <https://doi.org/10.1145/509907.509985>.

Friedgut, Ehud. 1999. “Sharp Thresholds of Graph Properties, and the $k$-SAT Problem.” *Journal of the American Mathematical Society* 12 (4): 1017–54. <https://doi.org/10.1090/S0894-0347-99-00305-7>.

Kaporis, Alexis C., Lefteris M. Kirousis, and Efthimios G. Lalas. 2006. “The Probabilistic Analysis of a Greedy Satisfiability Algorithm.” *Random Structures & Algorithms* 28 (4): 444–80. <https://doi.org/10.1002/rsa.20104>.

Mertens, Stephan, Marc Mézard, and Riccardo Zecchina. 2006. “Threshold Values of Random $K$-SAT from the Cavity Method.” *Random Structures & Algorithms* 28 (3): 340–73. <https://doi.org/10.1002/rsa.20090>.

Back to top
