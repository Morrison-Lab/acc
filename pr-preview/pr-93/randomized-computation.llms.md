# Randomized computation

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-24 23:28:34 (PST)

Some algorithms toss coins, and accept a small chance of a wrong answer in return for a simpler or faster method. A [probabilistic Turing machine](#def-probabilistic-turing-machine) models such an algorithm, and [BPP](#def-class-bpp) is the class of problems that these machines [decide with bounded error](#def-bounded-error) in [polynomial time](#def-probabilistic-running-time). The bound on the error is a matter of choice: [running the machine many times and taking a majority vote](#thm-bpp-error-reduction) makes the error as small as we like. As of 2009, [no one knew](#rem-bpp-vs-p) whether coins let polynomial-time algorithms solve more problems, but every problem in BPP has [circuits of polynomial size](circuits.llms.md#def-p-poly).

# 1 Algorithms that toss coins

> **NOTE:**
>
> **Definition 1 (Probabilistic Turing machine)** A **probabilistic Turing machine** is a [Turing machine](models-of-computation.llms.md#def-turing-machine) $M$ that has two transition functions, $\delta_0$ and $\delta_1$. At each step it tosses a fair coin, [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of its earlier coins, to choose which of the two functions it uses for that step (adapted from [Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)). The output $M(x)$ on an input $x$ depends on the coins, so it is random.

> **NOTE:**
>
> *Remark 1* (A machine can ignore a coin). A [probabilistic Turing machine](#def-probabilistic-turing-machine) tosses a coin at every step, but the coin has no effect where $\delta_0$ and $\delta_1$ agree. So a machine can take steps that use no randomness, and an algorithm that needs only a few random bits can still take many steps.

> **NOTE:**
>
> **Definition 2 (Running time of a probabilistic Turing machine)** Let $T$ be a function from the nonnegative integers to the nonnegative integers. A [probabilistic Turing machine](#def-probabilistic-turing-machine) **runs in time** $T(n)$ if on every input $x$ it [halts](models-of-computation.llms.md#def-turing-machine) within $T(|x|)$ steps, whatever its coins show (adapted from [Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)). It runs in **polynomial time** if it runs in time $T(n)$ with $T(n) = {O\mathopen{}\left(n^c\right)\mathclose{}}$ for some constant $c$ ([big-O notation](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o)).

> **NOTE:**
>
> **Definition 3 (Coin string)** Let $M$ be a [probabilistic Turing machine](#def-probabilistic-turing-machine) that [runs in time](#def-probabilistic-running-time) $T(n)$, let $x$ be an input, and let $m = T(|x|)$. A **coin string** for $x$ is a string of $m$ bits, one for each step that $M$ could take:
>
> $$r = r_1 r_2 \cdots r_m \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m.
> \tag{1}$$
>
> Let $M(x; r)$ denote the output of $M$ on $x$ when each step $i$ uses the transition function $\delta_{r_i}$. Bits after the step at which $M$ [halts](models-of-computation.llms.md#def-turing-machine) are ignored (adapted from [Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Theorem 1 (The probability of an output is the share of coin strings that give it)** Let $M$ be a [probabilistic Turing machine](#def-probabilistic-turing-machine) that [runs in time](#def-probabilistic-running-time) $T(n)$, let $x$ be an input, and let $m = T(|x|)$. The probability ${\Pr\mathopen{}\left(M(x) = z\right)\mathclose{}}$ that $M$ outputs a string $z$ on input $x$ is the share of the $2^m$ [coin strings](#def-coin-string) that make it output $z$:
>
> $${\Pr\mathopen{}\left(M(x) = z\right)\mathclose{}}
> = \frac{{\mathopen{}\left|{\mathopen{}\left\{r \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m : M(x; r) = z\right\}\mathclose{}}\right|\mathclose{}}}{2^m}
> \tag{2}$$
>
> ([Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Toss all $m$ coins before the machine starts, and let it read one per step. This changes nothing about the output, since the coins do not depend on what the machine does. The $m$ coins are fair and [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so each [coin string](#def-coin-string) $r \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$ comes up with probability $1 / 2^m$. The output is $M(x; r)$ when the coins show $r$. Adding $1 / 2^m$ over the coin strings $r$ with $M(x; r) = z$ gives [Equation 2](#eq-coin-string-probability).

> **NOTE:**
>
> **Example 1 (A machine that outputs 1 only when both of its coins are 1)** Let $M$ be a [probabilistic Turing machine](#def-probabilistic-turing-machine) that ignores its input and takes two steps:
>
> 1.  Move the output head off $\triangleright$, and go to a state that records the first coin.
> 2.  Write $1$ on the output tape if both coins were $1$, and $0$ otherwise, then [halt](models-of-computation.llms.md#def-turing-machine).
>
> $M$ [runs in time](#def-probabilistic-running-time) $T(n) = 2$, so the [coin strings](#def-coin-string) for every input $x$ are the four strings of two bits:
>
> | $r$  | $M(x; r)$ |
> |:----:|:---------:|
> | $00$ |    $0$    |
> | $01$ |    $0$    |
> | $10$ |    $0$    |
> | $11$ |    $1$    |
>
> Table 1: The output of the two-coin machine for each of its coin strings.
>
> One of the four rows of [Table 1](#tbl-two-coin-machine) has output $1$, so by [Theorem 1](#thm-coin-string-probability),
>
> $${\Pr\mathopen{}\left(M(x) = 1\right)\mathclose{}} = \frac{1}{4}
> \quad \text{and} \quad
> {\Pr\mathopen{}\left(M(x) = 0\right)\mathclose{}} = \frac{3}{4}.
> \tag{3}$$

> **NOTE:**
>
> **Theorem 2 (Freivalds’s test: a wrong matrix product is caught at least half the time)** Let $\mathbf{A}$, $\mathbf{B}$, and $\mathbf{C}$ be $n \times n$ matrices of real numbers, and [choose](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) a vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ at random. The test passes when $\mathbf{A} (\mathbf{B} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{C} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. A correct product always passes the test, and a wrong product passes it with probability at most one half:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\mathbf{A} (\mathbf{B} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{C} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} &= 1
>   &&\text{if } \mathbf{A} \mathbf{B} = \mathbf{C}, \\
> {\Pr\mathopen{}\left(\mathbf{A} (\mathbf{B} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{C} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\right)\mathclose{}} &\le \frac{1}{2}
>   &&\text{if } \mathbf{A} \mathbf{B} \ne \mathbf{C}
> \end{aligned}
> \tag{4}$$
>
> (adapted from [Freivalds 1979](#ref-freivalds1979fast)).

> **NOTE:**
>
> *Proof*. Matrix multiplication is associative, so $\mathbf{A} (\mathbf{B} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = (\mathbf{A} \mathbf{B}) \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$, which equals $\mathbf{C} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ when $\mathbf{A} \mathbf{B} = \mathbf{C}$.
>
> Now suppose $\mathbf{A} \mathbf{B} \ne \mathbf{C}$, and let $\mathbf{D} = \mathbf{A} \mathbf{B} - \mathbf{C}$. Then $\mathbf{A} (\mathbf{B} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{C} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ exactly when $\mathbf{D} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is the zero vector. Some entry $D_{ij}$ of $\mathbf{D}$ is not $0$. Pair each vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ with the vector $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}'$ that differs from it only in entry $j$. Entry $i$ of $\mathbf{D} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}' - \mathbf{D} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ is
>
> $$\sum_{k=1}^n D_{ik} (x'_k - x_k)
> = D_{ij} (x'_j - x_j)
> = \pm D_{ij}
> \ne 0,
> \tag{5}$$
>
> since $x'_k = x_k$ for every $k \ne j$, and one of $x'_j$ and $x_j$ is $1$ and the other is $0$. So $\mathbf{D} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ and $\mathbf{D} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}'$ differ, and at most one of them is the zero vector. The $2^n$ vectors form $2^{n - 1}$ such pairs, so at most $2^{n - 1}$ of the $2^n$ equally likely vectors make $\mathbf{D} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ the zero vector. The probability is at most $2^{n - 1} / 2^n = 1/2$.

> **NOTE:**
>
> **Example 2 (Checking a matrix product without computing it)** Someone hands over three $n \times n$ matrices and claims that $\mathbf{A} \mathbf{B} = \mathbf{C}$. Computing $\mathbf{A} \mathbf{B}$ by inner products [costs](matrix-operations.llms.md#exm-matrix-product-cost) ${\Theta\mathopen{}\left(n^3\right)\mathclose{}}$ operations. [Theorem 2](#thm-freivalds) gives a cheaper test: choose $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}\in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ at random, and pass the claim if $\mathbf{A} (\mathbf{B} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}) = \mathbf{C} \mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$. The test takes three matrix-vector products, which [cost](matrix-operations.llms.md#exm-matrix-vector-cost) ${\Theta\mathopen{}\left(n^2\right)\mathclose{}}$ operations, and $n$ comparisons.
>
> A correct claim always passes. A wrong claim passes one test with probability at most $1/2$, so it passes $k$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) tests with probability at most $1 / 2^k$.
>
> [Figure 1](#fig-freivalds) runs the test on a claim that is wrong in one entry. That claim passes a test exactly when the entry of $\mathord{\smash[b]{\underset{\raise.3ex\hbox{$\scriptstyle\sim$}}{x}}\vphantom{x}}$ that multiplies the wrong entry is $0$, so each test passes it with probability exactly $1/2$, and the simulated shares follow the bound.
>
> Show code
>
> ``` downlit
> set.seed(201)
> n <- 20
> a <- matrix(sample(-5:5, n^2, replace = TRUE), n, n)
> b <- matrix(sample(-5:5, n^2, replace = TRUE), n, n)
> claimed <- a %*% b
> claimed[3, 7] <- claimed[3, 7] + 1
>
> trials <- 20000
> max_tests <- 8
> # one random 0-1 vector per column, max_tests columns per trial
> x <- matrix(sample(0:1, n * trials * max_tests, replace = TRUE), nrow = n)
> passes <- colSums(a %*% (b %*% x) != claimed %*% x) == 0
> passes <- matrix(passes, nrow = max_tests)
> passes_all <- apply(passes, 2, cumprod)
>
> shares <- tibble::tibble(
>   tests = seq_len(max_tests),
>   share = rowMeans(passes_all)
> )
>
> ggplot2::ggplot(shares, ggplot2::aes(x = tests, y = share)) +
>   ggplot2::geom_function(fun = function(k) 1 / 2^k, linetype = "dashed") +
>   ggplot2::geom_point() +
>   ggplot2::scale_x_continuous(breaks = shares$tests) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(
>     x = "number of tests k",
>     y = "share passing all k tests"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Points at k = 1 to 8 fall along a dashed straight line on a logarithmic vertical axis, from one half at k = 1 to about 0.004 at k = 8.](randomized-computation_files/figure-html/fig-freivalds-1.png)](randomized-computation_files/figure-html/fig-freivalds-1.png "Figure 1: Share of 20,000 simulated trials in which a wrong matrix product passes all of its first k random-vector tests (points), and the bound 1 / 2^k (dashed line), on a logarithmic vertical axis. The claimed product of two 20 \times 20 integer matrices is wrong in one entry.")
>
> Figure 1: Share of 20,000 simulated trials in which a wrong matrix product passes all of its first $k$ random-vector tests (points), and the bound $1 / 2^k$ (dashed line), on a logarithmic vertical axis. The claimed product of two $20 \times 20$ integer matrices is wrong in one entry.

# 2 Bounded error

> **NOTE:**
>
> **Definition 4 (Deciding a problem with bounded error)** Let $L$ be a [decision problem](p-and-np.llms.md#def-decision-problem), and let $\varepsilon\in [0, 1/2)$. A [probabilistic Turing machine](#def-probabilistic-turing-machine) $M$ **decides** $L$ with error at most $\varepsilon$ if, for every input $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$:
>
> - $M$ [halts](models-of-computation.llms.md#def-turing-machine) whatever its coins show;
> - $M$ outputs the wrong answer with probability at most $\varepsilon$.
>
> In symbols, the second condition is
>
> $${\Pr\mathopen{}\left(M(x) \ne {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}\right)\mathclose{}} \le \varepsilon,
> \tag{6}$$
>
> where the indicator ${\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}$ is $1$ if $x \in L$ and $0$ otherwise (adapted from [Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Remark 2* (The chance is in the coins, not in the input). The probability in [Equation 6](#eq-bounded-error) is over the coins of $M$ only. The bound must hold for every input $x$, so $M$ is right on each one with probability at least $1 - \varepsilon$, which is $2/3$ for $\varepsilon= 1/3$ ([Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)). An algorithm with no coins that is right on most inputs is different: it fails every time on the other inputs.
>
> The definition keeps $\varepsilon$ below $1/2$ because a machine that outputs a single coin toss is wrong with probability $1/2$ on every input, whatever the problem is.

> **NOTE:**
>
> **Definition 5 (The class BPP)** **BPP** is the set of [decision problems](p-and-np.llms.md#def-decision-problem) $L$ such that some [probabilistic Turing machine](#def-probabilistic-turing-machine) [decides](#def-bounded-error) $L$ with error at most $1/3$ and [runs in polynomial time](#def-probabilistic-running-time). The name stands for *bounded-error [probabilistic polynomial time](#def-probabilistic-running-time)* ([Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Theorem 3 (Coins can be replaced by exponential time)** Every [decision problem](p-and-np.llms.md#def-decision-problem) in [P](p-and-np.llms.md#def-class-p) is in [BPP](#def-class-bpp), and every decision problem in BPP is in ${\mathrm{DTIME}\mathopen{}\left(2^{n^c}\right)\mathclose{}}$ for some positive integer $c$:
>
> $$\mathrm{P}\subseteq \mathrm{BPP} \subseteq \bigcup_{c \ge 1} {\mathrm{DTIME}\mathopen{}\left(2^{n^c}\right)\mathclose{}}
> \tag{7}$$
>
> ([Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $L$ be in P. A [Turing machine](models-of-computation.llms.md#def-turing-machine) that [decides](p-and-np.llms.md#def-decision-problem) $L$ in [polynomial time](p-and-np.llms.md#def-runs-in-time) is a [probabilistic Turing machine](#def-probabilistic-turing-machine) whose two transition functions are equal. It decides $L$ with error $0$, so $L$ is in [BPP](#def-class-bpp).
>
> Now let $L$ be in BPP. Some probabilistic Turing machine $M$ [decides](#def-bounded-error) $L$ with error at most $1/3$ and [runs in time](#def-probabilistic-running-time) $T(n) = a n^k + a$ for some positive integers $a$ and $k$. Given an input $x$ of length $n$, a machine with no coins does the following:
>
> 1.  Compute $m = T(n)$.
> 2.  Run through all $2^m$ [coin strings](#def-coin-string) $r \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$. For each one, simulate $M$ on $x$ with coins $r$ to find $M(x; r)$.
> 3.  Count the strings $r$ with $M(x; r) = 1$.
> 4.  Output $1$ if the count is more than $2^m / 2$, and $0$ otherwise.
>
> By [Theorem 1](#thm-coin-string-probability), the count divided by $2^m$ is ${\Pr\mathopen{}\left(M(x) = 1\right)\mathclose{}}$, which is at least $2/3$ if $x \in L$ and at most $1/3$ if $x \notin L$. So the machine decides $L$.
>
> Each simulation takes ${O\mathopen{}\left(m\right)\mathclose{}}$ steps, including clearing the work tapes afterward, since $M$ uses at most $m + 1$ cells of each tape, and so does moving to the next string and updating the count. Computing $m$ takes a number of steps polynomial in $n$, which is ${O\mathopen{}\left(2^m\right)\mathclose{}}$, since $m = a n^k + a$ is at least $n$ when $a$ and $k$ are positive integers. So the [running time](p-and-np.llms.md#def-running-time) is
>
> $$\begin{aligned}
> {O\mathopen{}\left(m 2^m\right)\mathclose{}}
> &= {O\mathopen{}\left(2^{2m}\right)\mathclose{}} &&\text{since } m \le 2^m \\
> &= {O\mathopen{}\left(2^{2 a n^k + 2 a}\right)\mathclose{}} &&\text{since } m = a n^k + a \\
> &= {O\mathopen{}\left(2^{4 a n^k}\right)\mathclose{}} &&\text{since } 2 a \le 2 a n^k \text{ for every } n \ge 1 \\
> &= {O\mathopen{}\left(2^{n^{k + 1}}\right)\mathclose{}} &&\text{since } 4 a n^k \le n^{k + 1} \text{ for every } n \ge 4a.
> \end{aligned}
> \tag{8}$$
>
> Taking $c = k + 1$ finishes the proof.

> **NOTE:**
>
> *Remark 3* (Whether coins help is open). As of 2009, no one had proved that [BPP](#def-class-bpp) equals [P](p-and-np.llms.md#def-class-p), or that it does not. Arora and Barak report that many complexity theorists believe that the two are equal, so that every [polynomial-time](#def-probabilistic-running-time) algorithm with coins that [decides a problem with bounded error](#def-bounded-error) could be replaced by one without them that is slower by at most a polynomial factor ([Arora and Barak 2009, sec. 7.1](#ref-arora2009computational)). Even then, coins could still save time within P, as the test in [Example 2](#exm-freivalds) does compared with multiplying the matrices by inner products.

# 3 One-sided error

> **NOTE:**
>
> **Definition 6 (The class RP)** **RP** is the set of [decision problems](p-and-np.llms.md#def-decision-problem) $L$ such that some [probabilistic Turing machine](#def-probabilistic-turing-machine) $M$ [runs in polynomial time](#def-probabilistic-running-time) and, for every input $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$,
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M(x) = 1\right)\mathclose{}} &\ge \frac{2}{3} &&\text{if } x \in L, \\
> {\Pr\mathopen{}\left(M(x) = 1\right)\mathclose{}} &= 0 &&\text{if } x \notin L
> \end{aligned}
> \tag{9}$$
>
> ([Arora and Barak 2009, sec. 7.3](#ref-arora2009computational)).

> **NOTE:**
>
> **Definition 7 (The class coRP)** **coRP** is the set of [decision problems](p-and-np.llms.md#def-decision-problem) $L$ whose [complement](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-complement), the set of strings not in $L$, is in [RP](#def-class-rp):
>
> $$\mathrm{coRP} \stackrel{\text{def}}{=}{\mathopen{}\left\{L \subseteq {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* : {\mathopen{}\left\{0, 1\right\}\mathclose{}}^* \setminus L \in \mathrm{RP}\right\}\mathclose{}}
> \tag{10}$$
>
> ([Arora and Barak 2009, sec. 7.3](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 3 (The matrix-product test errs on one side only)** Let $L$ be the [decision problem](p-and-np.llms.md#def-decision-problem) whose yes inputs are the triples of square integer matrices $(\mathbf{A}, \mathbf{B}, \mathbf{C})$ with $\mathbf{A} \mathbf{B} = \mathbf{C}$. Let $M$ run the test of [Example 2](#exm-freivalds) twice with [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) vectors, and output $1$ when at least one of the two tests fails. An input that does not encode three square matrices of the same dimensions also gets the output $1$.
>
> - If $x \in L$, both tests pass, so $M(x) = 1$ with probability $0$.
> - If $x \notin L$ encodes three matrices, both tests pass with probability at most $1/2 \cdot 1/2 = 1/4$, so $M(x) = 1$ with probability at least $3/4$, which is more than $2/3$.
>
> For $n \times n$ matrices, the two tests need $2n$ random bits and a number of additions, multiplications, and comparisons that is polynomial in $n$. Let $b$ be the number of bits in the longest entry. Every number that the tests compute is then a sum of at most $n^2 + n$ terms, each a product of at most two entries, so it has ${O\mathopen{}\left(b + \log_2 (n + 1)\right)\mathclose{}}$ bits. The input is at least as long as $n$ and as $b$, so each operation takes a number of steps polynomial in the input length $|x|$, and $M$ [runs in polynomial time](#def-probabilistic-running-time). So the [complement](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-complement) of $L$ is in [RP](#def-class-rp), and $L$ is in [coRP](#def-class-corp). Swapping the outputs $0$ and $1$ of $M$ gives a machine that [decides](#def-bounded-error) $L$ with error at most $1/4$, so $L$ is in [BPP](#def-class-bpp) as well.
>
> An output of $1$ from $M$ proves that the input is not in $L$, while an output of $0$ is only evidence that it is. This $L$ is also in [P](p-and-np.llms.md#def-class-p), since multiplying the matrices by inner products [decides](p-and-np.llms.md#def-decision-problem) it, with numbers of the same length. Here the coins save time compared with that method, but they do not solve a problem outside P.

> **NOTE:**
>
> **Theorem 4 (RP lies inside both BPP and NP)** Every [decision problem](p-and-np.llms.md#def-decision-problem) in [RP](#def-class-rp) is in both [BPP](#def-class-bpp) and [NP](p-and-np.llms.md#def-class-np):
>
> $$\mathrm{RP} \subseteq \mathrm{BPP}
> \quad \text{and} \quad
> \mathrm{RP} \subseteq \mathrm{NP}
> \tag{11}$$
>
> ([Arora and Barak 2009, sec. 7.3](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $L$ be in [RP](#def-class-rp), and let $M$ be a [probabilistic Turing machine](#def-probabilistic-turing-machine) that satisfies [Equation 9](#eq-class-rp) and [runs in time](#def-probabilistic-running-time) $T(n) = a n^k + a$ for some positive integers $a$ and $k$.
>
> **[BPP](#def-class-bpp).** Change $M$ to output $0$ whenever it would output anything other than $1$. In $T(n)$ steps the output head moves at most $T(n)$ cells away from $\triangleright$, so moving it back, checking the output, and replacing it adds ${O\mathopen{}\left(T(n)\right)\mathclose{}}$ steps, and the changed machine still [runs in polynomial time](#def-probabilistic-running-time). If $x \in L$, it is wrong with probability at most $1 - 2/3 = 1/3$. If $x \notin L$, it is never wrong. So it [decides](#def-bounded-error) $L$ with error at most $1/3$, and $L$ is in BPP.
>
> **NP.** Use a [coin string](#def-coin-string) as the [certificate](p-and-np.llms.md#def-class-np). The time bound $T$ is a polynomial, so certificates of $T(|x|)$ bits are allowed. Let the verifier $V(x, u)$ take a string $u$ of $T(|x|)$ bits, simulate $M$ on $x$ with coins $u$, and output $1$ exactly when $M(x; u) = 1$. It [runs in time polynomial](p-and-np.llms.md#def-runs-in-time) in $|x|$. By [Theorem 1](#thm-coin-string-probability), some $u$ has $V(x, u) = 1$ exactly when ${\Pr\mathopen{}\left(M(x) = 1\right)\mathclose{}} > 0$, which by [Equation 9](#eq-class-rp) holds exactly when $x \in L$. So $L$ is in [NP](p-and-np.llms.md#def-class-np).

# 4 Making the error small

> **NOTE:**
>
> **Definition 8 (Majority-vote machine)** Let $M$ be a [probabilistic Turing machine](#def-probabilistic-turing-machine), and let $k$ be an odd positive integer. The **majority-vote machine** $M_k$ runs $M$ on its input $k$ times, with new coins each time, and outputs $1$ if more than half of the runs output $1$, and $0$ otherwise:
>
> $$M_k(x) = {\mathbb{1}\mathopen{}\left(\text{more than } \frac{k}{2} \text{ of the } k \text{ runs of } M \text{ on } x \text{ output } 1\right)\mathclose{}}
> \tag{12}$$
>
> (adapted from [Arora and Barak 2009, sec. 7.4.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Theorem 5 (The error of a majority vote is exponentially small in the number of runs)** Let $M$ [decide](#def-bounded-error) $L$ with error at most $1/3$, and let $k$ be an odd positive integer. The error of the [majority-vote machine](#def-majority-machine) $M_k$ is exponentially small in the number of runs $k$ on every input $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$:
>
> $${\Pr\mathopen{}\left(M_k(x) \ne {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}\right)\mathclose{}} \le \text{e}^{-k/18}
> \tag{13}$$
>
> (adapted from [Arora and Barak 2009, sec. 7.4.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Fix an input $x$. For $i = 1, \dots, k$, let $Z_i$ be $1$ if run $i$ outputs something other than ${\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}$, and $0$ otherwise. The runs use separate coins, so $Z_1, \dots, Z_k$ are [independent and identically distributed](https://morrison-lab.github.io/pds/independence.html#def-iid). Their mean $\mu$ is the probability that one run is wrong, which is at most one third:
>
> $$\mu \le \frac{1}{3}.
> \tag{14}$$
>
> Let $\bar{Z}$ be the average of $Z_1, \dots, Z_k$, the share of the runs that are wrong.
>
> If more than $k / 2$ of the runs are right, then $M_k(x)$ is right:
>
> - If $x \in L$, more than $k / 2$ runs output $1$, so $M_k$ outputs $1$.
> - If $x \notin L$, more than $k / 2$ runs output $0$, so fewer than $k / 2$ output $1$, and $M_k$ outputs $0$.
>
> So the majority vote is wrong only if at least half of the runs are wrong, which is the event $\bar{Z} \ge 1/2$. Therefore
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M_k(x) \ne {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}\right)\mathclose{}}
> &\le {\Pr\mathopen{}\left(\bar{Z} \ge \frac{1}{2}\right)\mathclose{}} \\
> &= {\Pr\mathopen{}\left(\bar{Z} - \mu \ge \frac{1}{2} - \mu\right)\mathclose{}} \\
> &\le {\Pr\mathopen{}\left(\bar{Z} - \mu \ge \frac{1}{6}\right)\mathclose{}}
>   &&\text{since } \mu \le \frac{1}{3} \\
> &\le \text{e}^{-2 k (1/6)^2}
>   &&\text{by Hoeffding's inequality} \\
> &= \text{e}^{-k/18}.
> \end{aligned}
> \tag{15}$$
>
> [Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-hoeffding) applies because each $Z_i$ lies in $[0, 1]$.

> **NOTE:**
>
> **Example 4 (Counting the votes that give a small error)** Suppose each run of $M$ outputs $0$ or $1$ and is wrong with probability exactly $1/3$. The number of wrong runs out of $k$ then has a [binomial distribution](https://morrison-lab.github.io/pds/distributions.html#def-binomial) with $k$ trials and success probability $1/3$, so the error of the [majority-vote machine](#def-majority-machine) $M_k$ can be computed exactly. For $k = 3$, the machine is wrong when 2 or 3 runs are wrong, which has probability
>
> $$3 \cdot \mathopen{}\left(\frac{1}{3}\right)\mathclose{}^2 \cdot \frac{2}{3} + \mathopen{}\left(\frac{1}{3}\right)\mathclose{}^3
> = \frac{6}{27} + \frac{1}{27}
> = \frac{7}{27}
> \approx 0.26.
> \tag{16}$$
>
> [Figure 2](#fig-majority-vote) compares the exact error with the bound of [Theorem 5](#thm-bpp-error-reduction). An error of at most $0.01$ takes 47 runs, and the bound guarantees it from 83 runs on.
>
> Show code
>
> ``` downlit
> ggplot2::ggplot(votes, ggplot2::aes(x = runs, y = exact)) +
>   ggplot2::geom_function(
>     fun = function(k) exp(-k / 18),
>     linetype = "dashed"
>   ) +
>   ggplot2::geom_point(size = 1) +
>   ggplot2::scale_y_log10() +
>   ggplot2::labs(
>     x = "number of runs k",
>     y = "probability of a wrong output"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![On a logarithmic vertical axis, the points start at one third for k = 1 and fall along a nearly straight path to below two hundred-thousandths at k = 151. A dashed straight line, the bound, starts near 1 and stays above every point.](randomized-computation_files/figure-html/fig-majority-vote-1.png)](randomized-computation_files/figure-html/fig-majority-vote-1.png "Figure 2: Error of the majority vote of k runs, for odd k from 1 to 151, when each run is wrong with probability 1/3 (points), and the bound \text{e}^{-k/18} (dashed line), on a logarithmic vertical axis.")
>
> Figure 2: Error of the majority vote of $k$ runs, for odd $k$ from 1 to 151, when each run is wrong with probability $1/3$ (points), and the bound $\text{e}^{-k/18}$ (dashed line), on a logarithmic vertical axis.

> **NOTE:**
>
> **Corollary 1 (BPP machines can have exponentially small error)** Let $L$ be in [BPP](#def-class-bpp), and let $c$ be a positive integer. Some [probabilistic Turing machine](#def-probabilistic-turing-machine) $M'$ that [runs in polynomial time](#def-probabilistic-running-time) has an error ${\Pr\mathopen{}\left(M'(x) \ne {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}\right)\mathclose{}}$ that is exponentially small in the input length:
>
> $${\Pr\mathopen{}\left(M'(x) \ne {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}\right)\mathclose{}} \le 2^{-(|x|^c + 1)}
> \quad \text{for every } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^*
> \tag{17}$$
>
> (adapted from [Arora and Barak 2009, sec. 7.4.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $M$ [decide](#def-bounded-error) $L$ with error at most $1/3$ in [polynomial time](#def-probabilistic-running-time). On an input $x$ of length $n$, let $k$ be the smallest odd integer that is at least $18 (n^c + 1)$, and let $M'$ run the [majority-vote machine](#def-majority-machine) $M_k$ on $x$. By [Theorem 5](#thm-bpp-error-reduction),
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(M'(x) \ne {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}\right)\mathclose{}}
> &\le \text{e}^{-k/18} \\
> &\le \text{e}^{-(n^c + 1)} &&\text{since } k \ge 18 (n^c + 1) \\
> &\le 2^{-(n^c + 1)} &&\text{since } \text{e}\ge 2.
> \end{aligned}
> \tag{18}$$
>
> Computing $k$ takes a number of steps polynomial in $n$. The number of runs is $k = {O\mathopen{}\left(n^c\right)\mathclose{}}$. Each run, with the steps that count its output and reset the tapes, takes a number of steps polynomial in $n$. So $M'$ [runs in polynomial time](#def-probabilistic-running-time).

# 5 Replacing coins with circuits

> **NOTE:**
>
> **Theorem 6 (Every problem in BPP has polynomial-size circuits)** Every [decision problem](p-and-np.llms.md#def-decision-problem) in [BPP](#def-class-bpp) is in $\mathrm{P}/\mathrm{poly}$:
>
> $$\mathrm{BPP} \subseteq \mathrm{P}/\mathrm{poly}
> \tag{19}$$
>
> ([Arora and Barak 2009, sec. 7.5.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $L$ be in [BPP](#def-class-bpp). By [Corollary 1](#cor-bpp-tiny-error) with $c = 1$, some [probabilistic Turing machine](#def-probabilistic-turing-machine) $M$ [runs in time](#def-probabilistic-running-time) $m(n) = a n^k + a$ for some positive integers $a$ and $k$, and is wrong with probability at most $2^{-(n + 1)}$ on every input of length $n$.
>
> **One [coin string](#def-coin-string) works for every input of a given length.** Fix $n$, and let $m = m(n)$. Call a coin string $r \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$ *bad* for $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ if $M(x; r) \ne {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}$. By [Theorem 1](#thm-coin-string-probability), at most $2^m \cdot 2^{-(n + 1)}$ coin strings are bad for each $x$. There are $2^n$ inputs of length $n$, so the number of coin strings that are bad for at least one of them is at most
>
> $$2^n \cdot 2^m \cdot 2^{-(n + 1)} = 2^{m - 1} < 2^m.
> \tag{20}$$
>
> So some coin string $r_n \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$ is bad for no input of length $n$:
>
> $$M(x; r_n) = {\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}
> \quad \text{for every } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n.
> \tag{21}$$
>
> **Build the coin string into a circuit.** Let $L'$ be the set of strings $x r$, an input $x$ followed by a coin string $r$ of length $m(|x|)$, with $M(x; r) = 1$. The length $n + m(n)$ of such a string increases with $n$, so it determines $n$, and with it where $x$ ends. A [Turing machine](models-of-computation.llms.md#def-turing-machine) can therefore split the string and simulate $M$ on $x$ with coins $r$ in [polynomial time](p-and-np.llms.md#def-runs-in-time), so $L'$ is in [P](p-and-np.llms.md#def-class-p). By [the theorem that P lies inside](circuits.llms.md#thm-p-in-p-poly) $\mathrm{P}/\mathrm{poly}$, a [circuit family](circuits.llms.md#def-circuit-family) $D_0, D_1, \dots$ [decides](circuits.llms.md#def-circuit-family-decides) $L'$ with [size](circuits.llms.md#def-circuit-size) $|D_N| = {O\mathopen{}\left(N^b\right)\mathclose{}}$ for some constant $b$.
>
> For each $n$, take the circuit $D_{n + m(n)}$, and replace its last $m(n)$ input vertices by constant vertices that hold the bits of $r_n$. Call the result $C_n$. It has $n$ inputs, and on each $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ it outputs $1$ exactly when $M(x; r_n) = 1$, which by [Equation 21](#eq-bpp-good-coins) holds exactly when $x \in L$. So $C_0, C_1, \dots$ decides $L$. Replacing vertices does not change their number, so
>
> $$|C_n| = |D_{n + m(n)}|
> = {O\mathopen{}\left((n + a n^k + a)^b\right)\mathclose{}}
> = {O\mathopen{}\left(n^{k b}\right)\mathclose{}}.
> \tag{22}$$
>
> So $L$ is in $\mathrm{P}/\mathrm{poly}$.

> **NOTE:**
>
> *Remark 4* (The good coin strings exist, but the proof does not find them). The proof of [Theorem 6](#thm-bpp-in-p-poly) counts bad [coin strings](#def-coin-string), so it shows that a good $r_n$ exists for each $n$ without giving a fast way to compute one. A [circuit family](circuits.llms.md#def-circuit-family) may use a different $r_n$ for each input length, even if no fast program produces it. So the theorem puts [BPP](#def-class-bpp) inside $\mathrm{P}/\mathrm{poly}$, but it does not show that BPP equals [P](p-and-np.llms.md#def-class-p).

# 6 Exercises

> **NOTE:**
>
> **Exercise 1 (Repeating a one-sided test)** Let $L$ be in [RP](#def-class-rp), and let $M$ be a [probabilistic Turing machine](#def-probabilistic-turing-machine) that [runs in polynomial time](#def-probabilistic-running-time) and satisfies [Equation 9](#eq-class-rp). Let $k$ be a positive integer. Let $M'$ run $M$ on its input $k$ times with new coins each time, and output $1$ if at least one run outputs $1$, and $0$ otherwise.
>
> Show that $M'$ [decides](#def-bounded-error) $L$ with error at most $3^{-k}$.

> **NOTE:**
>
> *Solution 1*. $M$ [runs in polynomial time](#def-probabilistic-running-time), so each of the $k$ runs [halts](models-of-computation.llms.md#def-turing-machine) whatever its coins show, and so does $M'$.
>
> If $x \notin L$, each run outputs $1$ with probability $0$, so $M'(x) = 0$ with probability $1$, and $M'$ is never wrong.
>
> If $x \in L$, $M'$ is wrong only when all $k$ runs output something other than $1$. Each run does so with probability at most $1 - 2/3 = 1/3$. The runs use separate coins, so they are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), and the probabilities multiply:
>
> $${\Pr\mathopen{}\left(M'(x) \ne 1\right)\mathclose{}} \le \mathopen{}\left(\frac{1}{3}\right)\mathclose{}^k = 3^{-k}.
> \tag{23}$$
>
> In both cases the error is at most $3^{-k}$. A one-sided test needs no majority vote, since a single output of $1$ settles the answer.

> **NOTE:**
>
> **Exercise 2 (Combining the two one-sided errors)** Let $L$ be in both [RP](#def-class-rp) and [coRP](#def-class-corp).
>
> Describe a [probabilistic Turing machine](#def-probabilistic-turing-machine) that [runs in polynomial time](#def-probabilistic-running-time), never gives a wrong answer about whether its input is in $L$, and says “don’t know” with probability at most $1/3$ on every input.

> **NOTE:**
>
> *Solution 2*. Let $M$ be a [probabilistic Turing machine](#def-probabilistic-turing-machine) that [runs in polynomial time](#def-probabilistic-running-time) and satisfies [Equation 9](#eq-class-rp) for $L$, and let $M'$ be one for the [complement](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-complement) of $L$, which is in [RP](#def-class-rp) since $L$ is in [coRP](#def-class-corp). Run both on the input $x$:
>
> - if $M(x) = 1$, answer that $x \in L$;
> - if $M'(x) = 1$, answer that $x \notin L$;
> - if neither outputs $1$, say “don’t know”.
>
> $M$ outputs $1$ only when $x \in L$, and $M'$ outputs $1$ only when $x \notin L$, so the two never both output $1$, and an answer is never wrong.
>
> If $x \in L$, then $M(x) = 1$ with probability at least $2/3$. If $x \notin L$, then $M'(x) = 1$ with probability at least $2/3$. In both cases the machine answers with probability at least $2/3$, so it says “don’t know” with probability at most $1/3$. It runs two machines, one after the other, and each runs in polynomial time, so it does too.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, sec. 7.1](#ref-arora2009computational) to 7.5): [probabilistic Turing machines](randomized-computation.llms.md#def-probabilistic-turing-machine), [BPP](randomized-computation.llms.md#def-class-bpp), [RP](randomized-computation.llms.md#def-class-rp), error reduction, and [polynomial-size circuits for BPP](randomized-computation.llms.md#thm-bpp-in-p-poly). A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Freivalds, Rūsiņš. 1979. “Fast Probabilistic Algorithms.” In *Mathematical Foundations of Computer Science 1979*, vol. 74. Lecture Notes in Computer Science. Springer. <https://doi.org/10.1007/3-540-09526-8_5>.

Back to top
