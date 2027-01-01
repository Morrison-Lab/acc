# One-way functions and cryptography

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 23:45:42 (PST)

When all messages of one length are equally likely, a cipher with [perfect secrecy](https://morrison-lab.github.io/itds/perfect-secrecy.html#def-perfect-secrecy) needs [a key as long as the message](https://morrison-lab.github.io/itds/perfect-secrecy.html#thm-perfect-secrecy-key-entropy). Ciphers in daily use have short keys, so they are safe only from an attacker whose computing time is limited. [One-way functions](#def-one-way-function) are fast to compute and hard to invert. Nobody has proved that they exist, because [such a proof would show that P is not NP](#thm-one-way-implies-p-is-not-np). If they do exist, then [stretching a short key into a long pad](#thm-stream-cipher-hides) is safe.

# 1 Negligible probabilities

> **NOTE:**
>
> **Definition 1 (Negligible function)** Let $\varepsilon$ be a function from the [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) to $[0, \infty)$. It is **negligible** if it falls below the inverse of every polynomial:
>
> $$\varepsilon(n) < n^{-c}
> \quad \text{for every positive integer } c \text{ and every large enough } n
> \tag{1}$$
>
> (adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 1 (Two negligible functions and one that is not)** Express a function as $\varepsilon(n) = n^{-\kappa(n)}$. Then $\varepsilon$ is [negligible](#def-negligible) exactly when the exponent $\kappa(n)$ grows beyond every number. [Figure 1](#fig-negligible) shows the exponent for three functions:
>
> - For $2^{-n}$ it is $n / \log_2 n$, which grows beyond every number.
> - For $n^{-\log_2 n}$ it is $\log_2 n$, which does too, but slowly.
> - For $n^{-10}$ it is always $10$, so this function is not negligible.
>
> Show code
>
> ``` downlit
> exponent_grid <- tidyr::expand_grid(
>   size = exp(seq(log(2), log(1e5), length.out = 200)),
>   rule = c("2^(-n)", "n^(-log2(n))", "n^(-10)")
> )
> exponent_values <- dplyr::mutate(
>   exponent_grid,
>   exponent = dplyr::case_when(
>     rule == "2^(-n)" ~ size / log2(size),
>     rule == "n^(-log2(n))" ~ log2(size),
>     .default = 10
>   )
> )
>
> ggplot2::ggplot(
>   exponent_values,
>   ggplot2::aes(x = size, y = exponent, color = rule, linetype = rule)
> ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::scale_x_log10() +
>   ggplot2::coord_cartesian(ylim = c(0, 20)) +
>   ggplot2::labs(
>     x = "length of the input, n",
>     y = "exponent",
>     color = "function",
>     linetype = "function"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Three curves against n on a logarithmic axis from 2 to 100000. One is flat at 10. One is a straight line that passes 10 near n = 1000 and reaches about 17. One leaves the top of the plot, at 20, before n = 200.](cryptography_files/figure-html/fig-negligible-1.png)](cryptography_files/figure-html/fig-negligible-1.png "Figure 1: The exponent of three functions, written as powers of 1/n. A function is negligible when its exponent grows beyond every number.")
>
> Figure 1: The exponent of three functions, written as powers of $1/n$. A function is negligible when its exponent grows beyond every number.

> **NOTE:**
>
> **Proposition 1 (The sum of two negligible functions is negligible)** Let $\varepsilon_1$ and $\varepsilon_2$ be [negligible functions](#def-negligible). Then their sum is [negligible](#def-negligible) too:
>
> $$\varepsilon_1(n) + \varepsilon_2(n) < n^{-c}
> \quad \text{for every positive integer } c \text{ and every large enough } n
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Let $c$ be a positive integer. By [Equation 1](#eq-negligible), each function is below $n^{-(c + 1)}$ for every large enough $n$. So the sum is below $2 n^{-(c + 1)}$, and this bound is at most $n^{-c}$ for every $n \ge 2$.

> **NOTE:**
>
> **Example 2 (Two small chances of a break)** An attack succeeds if it guesses the key, with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-n}$, or if it finds a flaw, with probability $n^{-\log_2 n}$. Its probability of success is at most the sum of the two, which is [negligible](#def-negligible) by [Proposition 1](#prp-negligible-sum). For $n = 256$ the sum is about $2^{-64}$, because $256^{-8} = 2^{-64}$ is far larger than $2^{-256}$.

# 2 Functions that are hard to invert

> **NOTE:**
>
> **Definition 2 (One-way function)** Let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ that some [Turing machine](models-of-computation.llms.md#def-turing-machine) computes in time polynomial in the length of its input, and let $X_n$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. The function $f$ is a **one-way function** if every [probabilistic Turing machine](randomized-computation.llms.md#def-probabilistic-turing-machine) $A$ that [runs in polynomial time](randomized-computation.llms.md#def-probabilistic-running-time) finds a [preimage](https://morrison-lab.github.io/mcs/chapters/functions.html#def-preimage) of $f(X_n)$ only with [negligible](#def-negligible) [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$\varepsilon_A(n) = {\Pr\mathopen{}\left(f(A(1^n, f(X_n))) = f(X_n)\right)\mathclose{}}
> \quad \text{is negligible}
> \tag{3}$$
>
> ([Wikipedia contributors 2026b](#ref-wikipedia_one_way_function); [Diffie and Hellman 1976](#ref-diffie1976new); adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)).
>
> The machine also reads $1^n$, a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ ones, so it may use time polynomial in $n$ even when $f(X_n)$ is short.

> **NOTE:**
>
> **Example 3 (Powers of two modulo 101)** Let $f(x)$ be the [remainder](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) of $2^x$ after division by $101$, for $x$ from $0$ to $99$. Repeated squaring computes it fast, even for a large $x$:
>
> - $2^{8} = 256$ has remainder $54$.
> - $2^{16}$ has the remainder of $54^2$, which is $88$.
> - $2^{24}$ has the remainder of $54 \cdot 88$, which is $5$.
>
> Going back is harder. [Figure 2](#fig-modular-powers) shows no pattern that leads from a height to its $x$. For a [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) with hundreds of digits in place of $101$, no [polynomial-time](p-and-np.llms.md#def-runs-in-time) [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) for the way back is known ([Arora and Barak 2009, chap. 9](#ref-arora2009computational)).
>
> Show code
>
> ``` downlit
> power_points <- tibble::tibble(exponent = 0:99, remainder = powers)
>
> ggplot2::ggplot(
>   power_points,
>   ggplot2::aes(x = exponent, y = remainder)
> ) +
>   ggplot2::geom_point() +
>   ggplot2::labs(x = "exponent, x", y = "remainder of 2^x") +
>   ggplot2::theme_minimal()
> ```
>
> [![A hundred points scattered over the whole square from 0 to 99 across and 1 to 100 up, with no visible trend.](cryptography_files/figure-html/fig-modular-powers-1.png)](cryptography_files/figure-html/fig-modular-powers-1.png "Figure 2: Remainders of 2^x after division by 101. Each height from 1 to 100 occurs exactly once.")
>
> Figure 2: Remainders of $2^x$ after division by $101$. Each height from $1$ to $100$ occurs exactly once.

> **NOTE:**
>
> *Remark 1* (Multiplication is another candidate). The product of two [primes](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) takes time polynomial in $n$. To go back is to factor the product, for which no [polynomial-time](p-and-np.llms.md#def-runs-in-time) [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) is known ([Arora and Barak 2009, chap. 9](#ref-arora2009computational)). Nobody has proved that either candidate is [one-way](#def-one-way-function), and [Theorem 1](#thm-one-way-implies-p-is-not-np) shows why such a proof is out of reach today.

> **NOTE:**
>
> **Theorem 1 (A one-way function exists only if P is not NP)** If some function is [one-way](#def-one-way-function), then the classes [P](p-and-np.llms.md#def-class-p) and [NP](p-and-np.llms.md#def-class-np) differ:
>
> $$\mathrm{P}\ne \mathrm{NP}
> \tag{4}$$
>
> (adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Suppose that the two classes are equal. Let $f$ be a function that some [Turing machine](models-of-computation.llms.md#def-turing-machine) computes in [polynomial time](p-and-np.llms.md#def-runs-in-time). We show that $f$ is not [one-way](#def-one-way-function).
>
> Let $L$ be the set of triples $(1^n, y, u)$ for which some $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ starts with $u$ and has $f(x) = y$. Such an $x$ is a [certificate](p-and-np.llms.md#def-class-np) that can be checked in polynomial time, so $L$ is in $\mathrm{NP}$, and by assumption $L$ is in $\mathrm{P}$.
>
> To invert $y = f(x)$ for an unknown $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, start with the empty [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $u$ and repeat this step $n$ times:
>
> - Append $0$ to $u$ if $(1^n, y, u0)$ is in $L$.
> - Append $1$ to $u$ otherwise.
>
> After every step, some $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ with $f(x) = y$ still starts with $u$. After $n$ steps, $u$ has $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), so it is $x$ or another [preimage](https://morrison-lab.github.io/mcs/chapters/functions.html#def-preimage) of $y$. The $n$ tests take polynomial time in total, and they find a preimage with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1$, so $f$ is not one-way.

> **NOTE:**
>
> **Example 4 (Finding a preimage one bit at a time)** Let $f$ map a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of three [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) to its number of ones, in binary. Invert $y = 10$, which stands for two ones, as in the proof of [Theorem 1](#thm-one-way-implies-p-is-not-np):
>
> - Some string that starts with $0$ has two ones, namely $011$, so $u = 0$.
> - No string that starts with $00$ has two ones, so $u = 01$.
> - The string $010$ does not have two ones, so $u = 011$.
>
> The result $011$ is a [preimage](https://morrison-lab.github.io/mcs/chapters/functions.html#def-preimage) of $10$.

# 3 Discrete logarithms

> **NOTE:**
>
> **Definition 3 (Discrete logarithm)** Let $p$ be a [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime), and let $g$ be a *primitive root* of $p$: an integer that $p$ does not divide, and whose powers $g^0, g^1, \dots, g^{p - 2}$ have $p - 1$ different [remainders](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) after division by $p$. The **discrete logarithm** of $y \in {\mathopen{}\left\{1, \dots, p - 1\right\}\mathclose{}}$ is the exponent $x \in {\mathopen{}\left\{0, \dots, p - 2\right\}\mathclose{}}$ whose power is [congruent](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-congruence) to $y$:
>
> $$x = \log_g y
> \quad \text{if and only if} \quad
> g^x \equiv y \pmod{p}
> \tag{5}$$
>
> ([Wikipedia contributors 2026a](#ref-wikipedia_discrete_logarithm); adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 5 (Discrete logarithms modulo 11)** [Table 1](#tbl-powers-modulo-eleven) lists the powers of $2$ modulo the [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) $11$.
>
> | $x$   |   0 |   1 |   2 |   3 |   4 |   5 |   6 |   7 |   8 |   9 |
> |:------|----:|----:|----:|----:|----:|----:|----:|----:|----:|----:|
> | $2^x$ |   1 |   2 |   4 |   8 |   5 |  10 |   9 |   7 |   3 |   6 |
>
> Table 1: Powers of $2$ modulo $11$.
>
> All ten numbers in the second row are different, so $2$ is a primitive root of $11$. The [discrete logarithm](#def-discrete-logarithm) of $9$ is $6$, because $2^6 = 5 \cdot 11 + 9$. In [Figure 2](#fig-modular-powers), for the prime $101$, a discrete logarithm is the $x$ of the point at a given height.

> **NOTE:**
>
> **Theorem 2 (An algorithm for some discrete logarithms gives one for all of them)** Let $p$ be a [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) with a primitive root $g$, and let $\delta \in (0, 1]$ and $\varepsilon\in (0, 1)$. Let $A$ be an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) that finds the [discrete logarithm](#def-discrete-logarithm) of at least a share $\delta$ of the numbers in ${\mathopen{}\left\{1, \dots, p - 1\right\}\mathclose{}}$. Let $t = {\mathopen{}\left\lceil\frac{1}{\delta} {\ln\mathopen{}\left(\frac{1}{\varepsilon}\right)\mathclose{}}\right\rceil\mathclose{}}$. Then an algorithm $B$ that makes random choices and runs $A$ at most $t$ times finds the discrete logarithm of every number in that set with high [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $${\Pr\mathopen{}\left(B(y) = \log_g y\right)\mathclose{}} \ge 1 - \varepsilon
> \quad \text{for every } y \in {\mathopen{}\left\{1, \dots, p - 1\right\}\mathclose{}}
> \tag{6}$$
>
> (adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. **One try.** Draw $R$ [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, \dots, p - 2\right\}\mathclose{}}$, and let $Z$ be the [remainder](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) of $y g^R$ after division by $p$. Run $A$ on $Z$, and call its answer $a$. If $g^a \equiv Z \pmod{p}$, output the remainder of $a - R$ after division by $p - 1$.
>
> **The powers repeat.** The remainder of $g^{p - 1}$ equals that of $g^j$ for some $j \in {\mathopen{}\left\{0, \dots, p - 2\right\}\mathclose{}}$. If $j \ge 1$, divide by $g^j$: then $g^{p - 1 - j}$ has the same remainder as $g^0$, which a primitive root does not allow. So $j = 0$, and
>
> $$g^{p - 1} \equiv 1 \pmod{p}.
> \tag{7}$$
>
> By [Equation 7](#eq-generator-period), the remainder of a power of $g$ depends only on the remainder of the exponent after division by $p - 1$.
>
> **A try that passes the test is right.** If $g^a \equiv y g^R \pmod{p}$, then $g^{a - R} \equiv y \pmod{p}$, so the output is the [discrete logarithm](#def-discrete-logarithm) of $y$.
>
> **A try succeeds with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least** $\delta$. Let $x = \log_g y$. Then $Z \equiv g^{x + R} \pmod{p}$. The remainder of $x + R$ after division by $p - 1$ is uniform on ${\mathopen{}\left\{0, \dots, p - 2\right\}\mathclose{}}$, so $Z$ is uniform on ${\mathopen{}\left\{1, \dots, p - 1\right\}\mathclose{}}$, whatever $y$ is.
>
> **Repeat.** The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $B$ makes up to $t$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) tries. It fails only if all of them fail:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(B \text{ fails}\right)\mathclose{}} &\le \mathopen{}\left(1 - \delta\right)\mathclose{}^t && \text{(independent)} \\
> &\le {\operatorname{exp}\mathopen{}\left\{- \delta t\right\}\mathclose{}} && \text{(} 1 - \delta \le \text{e}^{-\delta} \text{)} \\
> &\le \varepsilon. && \text{(choice of the count)}
> \end{aligned}
> \tag{8}$$

> **NOTE:**
>
> **Example 6 (Solving one input in ten is enough)** Suppose that $A$ finds the [discrete logarithm](#def-discrete-logarithm) of one number in ten. To find any discrete logarithm with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $0.999$, [Theorem 2](#thm-discrete-logarithm-self-reduction) needs at most $70$ runs of $A$. [Figure 3](#fig-discrete-logarithm-self-reduction) shows the probability of success for other shares.
>
> Show code
>
> ``` downlit
> try_grid <- tidyr::expand_grid(tries = 0:100, share = c(0.5, 0.1, 0.02))
> try_values <- dplyr::mutate(
>   try_grid,
>   success = 1 - (1 - share)^tries,
>   share = factor(share, levels = c(0.5, 0.1, 0.02))
> )
>
> ggplot2::ggplot(
>   try_values,
>   ggplot2::aes(x = tries, y = success, color = share, linetype = share)
> ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::labs(
>     x = "number of tries",
>     y = "probability of success",
>     color = "share that A solves",
>     linetype = "share that A solves"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Three rising curves that level off at 1. For share 0.5 the curve is above 0.99 after 7 tries. For share 0.1 it is above 0.99 after 44 tries. For share 0.02 it reaches about 0.87 after 100 tries.](cryptography_files/figure-html/fig-discrete-logarithm-self-reduction-1.png)](cryptography_files/figure-html/fig-discrete-logarithm-self-reduction-1.png "Figure 3: Probability that at least one of several tries succeeds, when the algorithm A solves a given share of the inputs.")
>
> Figure 3: Probability that at least one of several tries succeeds, when the algorithm $A$ solves a given share of the inputs.

> **NOTE:**
>
> *Remark 2* (Discrete logarithms are hard almost everywhere or nowhere). Read [Theorem 2](#thm-discrete-logarithm-self-reduction) backward. If some [discrete logarithms](#def-discrete-logarithm) modulo $p$ are hard to find, then every fast [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) fails on almost all of them. A [one-way function](#def-one-way-function) needs this kind of hardness, because it must be hard to invert on a random input. An [NP-complete problem](reductions.llms.md#def-np-complete) is only known to be hard on its worst inputs, if P is not NP.

# 4 Generators for ciphers

> **NOTE:**
>
> **Definition 4 (Cryptographic pseudorandom generator)** Let $m$ be a function from the [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) to the positive integers with $m(n) > n$ and $m(n + 1) > m(n)$ for every $n$. Let $G$ be a function that maps each [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) to a string of $m(n)$ bits, and that some [Turing machine](models-of-computation.llms.md#def-turing-machine) computes in time polynomial in $n$. Let $U_n$ and $U_{m(n)}$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ and ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{m(n)}$. The function $G$ is a **cryptographic pseudorandom generator** if every [probabilistic Turing machine](randomized-computation.llms.md#def-probabilistic-turing-machine) $D$ that [runs in polynomial time](randomized-computation.llms.md#def-probabilistic-running-time) has a [negligible](#def-negligible) *advantage* in telling the output of $G$ from uniform bits:
>
> $$\varepsilon_D(n) = \mathopen{}\left|{\Pr\mathopen{}\left(D(G(U_n)) = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(D(U_{m(n)}) = 1\right)\mathclose{}}\right|\mathclose{}
> \quad \text{is negligible}
> \tag{9}$$
>
> (adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 7 (A generator that a short test sees through)** Read a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) as a number $s$ between $0$ and $2^n - 1$. Let $G(s)$ be $s$ followed by the [remainder](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) of $5 s + 3$ after division by $2^n$. So $G$ doubles the length. For $n = 8$ and $s = 100$, the first half of the output is 01100100, the number $100$, and the second half is 11110111, the number $247$.
>
> Let $D$ read the two halves of its input as numbers $s$ and $s'$, and output $1$ if $s'$ is the remainder of $5 s + 3$ after division by $2^n$. On an output of $G$ it always answers $1$. On $2 n$ uniform bits it answers $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-n}$. Its advantage is therefore $1 - 2^{-n}$, which is not [negligible](#def-negligible), and $G$ is not a [cryptographic pseudorandom generator](#def-cryptographic-generator). [Figure 4](#fig-weak-generator) shows what $D$ tests.
>
> Show code
>
> ``` downlit
> weak_outputs <- tibble::tibble(
>   first_half = 0:255,
>   second_half = next_block(first_half)
> )
>
> ggplot2::ggplot(
>   weak_outputs,
>   ggplot2::aes(x = first_half, y = second_half)
> ) +
>   ggplot2::geom_point(size = 1) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(x = "first half", y = "second half") +
>   ggplot2::theme_minimal()
> ```
>
> [![The points form five steep parallel line segments that together cross the square from 0 to 255 in both directions. The rest of the square is empty.](cryptography_files/figure-html/fig-weak-generator-1.png)](cryptography_files/figure-html/fig-weak-generator-1.png "Figure 4: Second half of the output of G against the first half, for n = 8. Uniform bits would fall anywhere in the square.")
>
> Figure 4: Second half of the output of $G$ against the first half, for $n = 8$. Uniform bits would fall anywhere in the square.

> **NOTE:**
>
> *Remark 3* (This generator is faster than its adversary). The [generators that replace coins](pseudorandom-generators.llms.md#def-pseudorandom-generator) fool only [circuits](circuits.llms.md#def-boolean-circuit) of one fixed size, and they may run longer than those circuits do. A cipher cannot allow that, because its users have ordinary computers and its attacker may have a much larger one. So a [cryptographic generator](#def-cryptographic-generator) runs in one fixed [polynomial time](p-and-np.llms.md#def-runs-in-time), and it must fool machines that run in every polynomial time.

> **NOTE:**
>
> **Theorem 3 (Doubling a seed gives a one-way function)** Let $G$ be a [cryptographic pseudorandom generator](#def-cryptographic-generator) with $m(n) = 2 n$. Then $G$ is a [one-way function](#def-one-way-function): for every [probabilistic Turing machine](randomized-computation.llms.md#def-probabilistic-turing-machine) $A$ that [runs in polynomial time](randomized-computation.llms.md#def-probabilistic-running-time), some such machine $D$ has
>
> $$\varepsilon_A(n) \le \varepsilon_D(n) + 2^{-n}.
> \tag{10}$$
>
> The right side is [negligible](#def-negligible). This theorem is adapted from Arora and Barak ([2009, chap. 9](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $D$ be the machine that reads a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $w$ of $2 n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), computes $z = A(1^n, w)$, and outputs $1$ exactly when $G(z) = w$.
>
> - On $w = G(U_n)$, it outputs $1$ exactly when $A$ finds a [preimage](https://morrison-lab.github.io/mcs/chapters/functions.html#def-preimage), which has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\varepsilon_A(n)$.
> - On $w = U_{2 n}$, it outputs $1$ only if $w$ is a value of $G$. There are at most $2^n$ values among the $2^{2 n}$ strings, so such a $w$ has probability at most $2^{-n}$.
>
> The advantage of $D$ is therefore at least $\varepsilon_A(n) - 2^{-n}$, which gives [Equation 10](#eq-generator-is-one-way). Its right side is [negligible](#def-negligible) by [Definition 4](#def-cryptographic-generator) and [Proposition 1](#prp-negligible-sum).

> **NOTE:**
>
> **Example 8 (An inverter that guesses the seed)** Let $A$ ignore $w$ and output a uniform [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). It finds the seed with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-n}$, so $\varepsilon_A(n) \ge 2^{-n}$ for every $G$. For a $G$ that maps different seeds to different outputs, $\varepsilon_A(n) = 2^{-n}$, which agrees with [Equation 10](#eq-generator-is-one-way).

> **NOTE:**
>
> *Remark 4* (Every one-way function gives a generator). The converse of [Theorem 3](#thm-generator-is-one-way) holds too, and its proof is much longer: from any [one-way function](#def-one-way-function) one can build a [cryptographic pseudorandom generator](#def-cryptographic-generator) ([Håstad et al. 1999](#ref-hastad1999pseudorandom)). So one-way functions are enough for the ciphers below.

# 5 Encryption with a short key

> **NOTE:**
>
> **Definition 5 (Stream cipher)** Let $G$ be a [cryptographic pseudorandom generator](#def-cryptographic-generator), and let the key $K$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. The **stream cipher** of $G$ is the cipher with this ciphertext for a message $x$ of $m(n)$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit):
>
> $$C = G(K) \oplus x,
> \tag{11}$$
>
> where $\oplus$ is the [exclusive or](circuits.llms.md#exm-xor-circuit), bit by bit ([Wiktionary contributors 2026](#ref-wiktionary_stream_cipher); adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)). A second exclusive or with $G(K)$ gives the message back.

> **NOTE:**
>
> **Example 9 (Two pictures under one key)** Encrypt two pictures of $24 \times 24$ black and white pixels with the same key. Each ciphertext in [Figure 5](#fig-key-used-twice) looks like noise. But an eavesdropper who has both can take their [exclusive or](circuits.llms.md#exm-xor-circuit). The key’s [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) then occur twice, so they vanish:
>
> $$\mathopen{}\left(G(K) \oplus x\right)\mathclose{} \oplus \mathopen{}\left(G(K) \oplus x'\right)\mathclose{} = x \oplus x'.
> \tag{12}$$
>
> So a key encrypts one message only, like the [one-time pad](https://morrison-lab.github.io/itds/perfect-secrecy.html#exr-pad-used-twice).
>
> Show code
>
> ``` downlit
> ggplot2::ggplot(
>   ordered_panels,
>   ggplot2::aes(x = across, y = up, fill = factor(ink))
> ) +
>   ggplot2::geom_raster() +
>   ggplot2::scale_fill_manual(values = c("white", "black")) +
>   ggplot2::facet_wrap(ggplot2::vars(panel), ncol = 3) +
>   ggplot2::coord_equal() +
>   ggplot2::theme_void() +
>   ggplot2::theme(
>     legend.position = "none",
>     strip.text = ggplot2::element_text(
>       margin = ggplot2::margin(t = 6, b = 4)
>     ),
>     panel.border = ggplot2::element_rect(
>       color = "gray50",
>       fill = NA,
>       linewidth = 0.5,
>       linetype = "solid"
>     )
>   )
> ```
>
> [![Five small square pictures. The first shows a ring and the second a diagonal cross. The two ciphertexts look like random dots. Their exclusive or shows the ring and the cross together, with white gaps where they overlap.](cryptography_files/figure-html/fig-key-used-twice-1.png)](cryptography_files/figure-html/fig-key-used-twice-1.png "Figure 5: Two pictures, their ciphertexts under the same key, and the exclusive or of the two ciphertexts.")
>
> Figure 5: Two pictures, their ciphertexts under the same key, and the exclusive or of the two ciphertexts.

> **NOTE:**
>
> **Theorem 4 (An efficient attacker cannot tell two messages apart)** Let $G$ be a [cryptographic pseudorandom generator](#def-cryptographic-generator). For each $n$, let $x_n$ and $x'_n$ be messages of $m(n)$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) that some [Turing machine](models-of-computation.llms.md#def-turing-machine) computes from $1^n$ in [polynomial time](p-and-np.llms.md#def-runs-in-time). Then every [probabilistic Turing machine](randomized-computation.llms.md#def-probabilistic-turing-machine) $D$ that [runs in polynomial time](randomized-computation.llms.md#def-probabilistic-running-time) answers alike on their ciphertexts, up to a small difference:
>
> $$\mathopen{}\left|{\Pr\mathopen{}\left(D(G(K) \oplus x_n) = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(D(G(K) \oplus x'_n) = 1\right)\mathclose{}}\right|\mathclose{}
> \quad \text{is negligible}
> \tag{13}$$
>
> (adapted from [Arora and Barak 2009, chap. 9](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $U$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{m(n)}$. Consider the machine that maps $w$ to $D(w \oplus x_n)$. It finds $n$ from the length of $w$ by computing $m(1), m(2), \dots$ until one is at least that length. If that value equals the length, its index is $n$, because $m$ is strictly increasing. Otherwise the machine outputs $0$. Since $m(i) \ge i$, the search ends within as many values as $w$ has [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Computing $m(i)$ takes one run of $G$ on $i$ bits, so all of this [runs in polynomial time](randomized-computation.llms.md#def-probabilistic-running-time). By [Equation 9](#eq-cryptographic-generator) its answers on $G(K)$ and on $U$ differ by a [negligible](#def-negligible) advantage:
>
> $$\varepsilon(n) = \mathopen{}\left|{\Pr\mathopen{}\left(D(G(K) \oplus x_n) = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(D(U \oplus x_n) = 1\right)\mathclose{}}\right|\mathclose{}.
> \tag{14}$$
>
> The same holds for $x'_n$, with an advantage $\varepsilon'(n)$. Both $U \oplus x_n$ and $U \oplus x'_n$ are uniform, because the [exclusive or](circuits.llms.md#exm-xor-circuit) with a fixed [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) only reorders the strings. So the two [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) with $U$ are equal, and the difference in [Equation 13](#eq-stream-cipher-hides) is at most $\varepsilon(n) + \varepsilon'(n)$. That sum is negligible by [Proposition 1](#prp-negligible-sum).

> **NOTE:**
>
> **Example 10 (A short key for a long message)** A film of one gigabyte has $8 \cdot 10^9$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). A [one-time pad](https://morrison-lab.github.io/itds/perfect-secrecy.html#exm-perfect-secrecy) needs a key of that length, and so does [every cipher with perfect secrecy](https://morrison-lab.github.io/itds/perfect-secrecy.html#thm-perfect-secrecy-key-entropy), if all films of that length are equally likely. A [stream cipher](#def-stream-cipher) can use a key of $128$ bits.
>
> For such films the stream cipher lacks [perfect secrecy](https://morrison-lab.github.io/itds/perfect-secrecy.html#def-perfect-secrecy), because its key is shorter than the film. An attacker with enough time can also try all $2^{128}$ keys, and keep those that give a film that plays. At $10^{12}$ keys a second, that takes about $1 \cdot 10^{19}$ years. [Theorem 4](#thm-stream-cipher-hides) is about attackers with less time than such a search takes.

# 6 Exercises

> **NOTE:**
>
> **Exercise 1 (A one-way function that shows half of its input)** Let $f$ be a [one-way function](#def-one-way-function) whose values are as long as its inputs. For [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $x$ and $z$ of the same length, let $h(xz) = f(x) z$: the value of $f$ on the first half, followed by the second half.
>
> Show that $h$ is a [one-way function](#def-one-way-function) on inputs of even length.

> **NOTE:**
>
> *Solution 1*. A [Turing machine](models-of-computation.llms.md#def-turing-machine) computes $h$ in [polynomial time](p-and-np.llms.md#def-runs-in-time), because one computes $f$. Let $A$ be a [probabilistic Turing machine](randomized-computation.llms.md#def-probabilistic-turing-machine) that tries to invert $h$ in polynomial time. Build a machine $B$ that tries to invert $f$. On the input $(1^n, y)$, it does these steps:
>
> - Draw $Z$ [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$.
> - Run $A$ on $(1^{2 n}, y Z)$.
> - Output the first half of the answer.
>
> If $y = f(X_n)$ for a uniform $X_n$, then $y Z$ is $h$ of a uniform [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $2 n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). If the answer $x' z'$ of $A$ is a [preimage](https://morrison-lab.github.io/mcs/chapters/functions.html#def-preimage) of $y Z$ under $h$, then $f(x') z' = y Z$. The values of $f$ are as long as its inputs, so $x' z'$ has $2 n$ bits, and each of $x'$ and $z'$ has $n$. The last $n$ bits agree, so $z' = Z$ and $f(x') = y$. So $B$ succeeds whenever $A$ does:
>
> $$\varepsilon_A(2 n) \le \varepsilon_B(n).
> \tag{15}$$
>
> The right side is [negligible](#def-negligible) because $f$ is [one-way](#def-one-way-function). For every positive integer $c$ and every large enough $n$, it is below $n^{-2 c}$, which is at most $(2 n)^{-c}$ when $n \ge 2$. So $\varepsilon_A$ is negligible on even lengths. Hence $h$ is one-way there.

> **NOTE:**
>
> **Exercise 2 (Finding a discrete logarithm through a shifted one)** Work modulo $11$ with the primitive root $2$, without the table in [Example 5](#exm-discrete-logarithm). Suppose that an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ only knows that $\log_2 1 = 0$ and $\log_2 2 = 1$.
>
> Find the [discrete logarithm](#def-discrete-logarithm) of $7$ with one try from the proof of [Theorem 2](#thm-discrete-logarithm-self-reduction), with $R = 4$.

> **NOTE:**
>
> *Solution 2*. Since $7 \cdot 2^4 = 10 \cdot 11 + 2$, the shifted number is $Z = 2$. The [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $A$ knows its [discrete logarithm](#def-discrete-logarithm), $a = 1$. Then $a - R = -3$, whose [remainder](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-remainder) after division by $10$ is $7$. So the answer is
>
> $$\log_2 7 = 7.
> \tag{16}$$
>
> Check: $2^7 = 11 \cdot 11 + 7$.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 9](#ref-arora2009computational)): [one-way functions](cryptography.llms.md#def-one-way-function), [cryptographic generators](cryptography.llms.md#def-cryptographic-generator), and zero-knowledge proofs, which this page leaves out. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Diffie, Whitfield, and Martin E. Hellman. 1976. “New Directions in Cryptography.” *IEEE Transactions on Information Theory* 22 (6): 644–54. <https://doi.org/10.1109/TIT.1976.1055638>.

Håstad, Johan, Russell Impagliazzo, Leonid A. Levin, and Michael Luby. 1999. “A Pseudorandom Generator from Any One-Way Function.” *SIAM Journal on Computing* 28 (4): 1364–96. <https://doi.org/10.1137/S0097539793244708>.

Wikipedia contributors. 2026a. *Discrete Logarithm — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Discrete_logarithm>.

Wikipedia contributors. 2026b. *One-Way Function — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/One-way_function>.

Wiktionary contributors. 2026. *Stream Cipher — Wiktionary, the Free Dictionary*. <https://en.wiktionary.org/wiki/stream_cipher>.

Back to top
