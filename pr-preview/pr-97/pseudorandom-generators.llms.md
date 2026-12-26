# Pseudorandom generators

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-26 09:45:32 (PST)

An algorithm in [BPP](randomized-computation.llms.md#def-class-bpp) tosses coins. A [pseudorandom generator](#def-pseudorandom-generator) stretches a few coin tosses, the seed, into a long string that [no small circuit can tell from coins](#def-pseudorandom-distribution). An algorithm that runs on such strings can [try every seed](#thm-generator-derandomizes) and needs no coins at all. A [generator](#def-pseudorandom-generator) that stretches its seed exponentially would show that [BPP equals P](#cor-strong-generator-bpp-is-p). As of 2009, [no such generator was known without an unproved assumption](#rem-derandomization-is-conditional), but [a problem that exponential time solves and only exponentially large circuits solve](#thm-hardness-derandomizes) would give one.

# 1 Strings that fool circuits

> **NOTE:**
>
> **Definition 1 (Pseudorandom string)** Let $m$ and $S$ be positive integers, and let $\varepsilon> 0$. Let $U_m$ be a string chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$. A random string $R$ in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$ is $(S, \varepsilon)$-pseudorandom if every [Boolean circuit](circuits.llms.md#def-boolean-circuit) $C$ with $m$ inputs and [size](circuits.llms.md#def-circuit-size) at most $S$ outputs $1$ on $R$ about as often as on $U_m$:
>
> $$\mathopen{}\left|{\Pr\mathopen{}\left(C(R) = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(C(U_m) = 1\right)\mathclose{}}\right|\mathclose{} < \varepsilon \tag{1}$$
>
> ([Arora and Barak 2009, sec. 20.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Remark 1* (Random enough for a small circuit). The left side of [Equation 1](#eq-pseudorandom-distribution) is the *gap* of $C$ on $R$. A [circuit](circuits.llms.md#def-boolean-circuit) with a large gap tells $R$ apart from fair coin tosses, and $R$ *fools* a circuit whose gap is less than $\varepsilon$. So a [pseudorandom string](#def-pseudorandom-distribution) fools every small circuit. It need not look random to a larger circuit.

> **NOTE:**
>
> **Example 1 (A repeated pattern gives a string away)** Toss two fair coins $z_1$ and $z_2$, and let $R = z_1 z_2 z_3$, where $z_3$ is the [exclusive or](circuits.llms.md#exm-xor-circuit) of $z_1$ and $z_2$. Each bit of $R$ alone is a fair coin. But $R$ takes only four of the eight strings of three bits, as [Figure 1](#fig-parity-generator) shows.
>
> Let $C$ output $1$ when the number of $1$s among its three input bits is even. $C$ is the negation of the exclusive or of the three bits. Each exclusive or of two values takes 4 gates, so $C$ has 3 input vertices, 8 gates for the two exclusive ors, and a NOT gate, and its [size](circuits.llms.md#def-circuit-size) is 12. The gap of $C$ on $R$ is
>
> $$\mathopen{}\left|{\Pr\mathopen{}\left(C(R) = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(C(U_3) = 1\right)\mathclose{}}\right|\mathclose{}
> = \mathopen{}\left|1 - \frac{4}{8}\right|\mathclose{}
> = \frac{1}{2}.
> \tag{2}$$
>
> So $R$ is not $(12, 1/2)$-[pseudorandom](#def-pseudorandom-distribution).
>
> Show code
>
> ``` downlit
> bits <- expand.grid(z3 = 0:1, z2 = 0:1, z1 = 0:1)
> strings <- paste0(bits$z1, bits$z2, bits$z3)
> is_even <- (bits$z1 + bits$z2 + bits$z3) %% 2 == 0
> panels <- c("three fair coins", "third bit computed")
> probabilities <- tibble::tibble(
>   string = rep(strings, times = 2),
>   source = factor(rep(panels, each = 8), levels = panels),
>   probability = c(rep(1 / 8, 8), ifelse(is_even, 1 / 4, 0))
> )
>
> ggplot2::ggplot(
>   probabilities,
>   ggplot2::aes(x = string, y = probability)
> ) +
>   ggplot2::geom_col() +
>   ggplot2::facet_wrap(ggplot2::vars(source)) +
>   ggplot2::labs(x = "three-bit string", y = "probability") +
>   ggplot2::theme_minimal()
> ```
>
> [![Two bar charts over the eight three-bit strings. On the left, all eight bars have height 0.125. On the right, the strings 000, 011, 101 and 110 have height 0.25, and the other four have height 0.](pseudorandom-generators_files/figure-html/fig-parity-generator-1.png)](pseudorandom-generators_files/figure-html/fig-parity-generator-1.png "Figure 1: Probability of each three-bit string when all three bits are fair coins (left) and when the third bit is the exclusive or of the first two (right).")
>
> Figure 1: Probability of each three-bit string when all three bits are fair coins (left) and when the third bit is the exclusive or of the first two (right).

> **NOTE:**
>
> **Proposition 1 (An exponentially large circuit can tell a stretched seed from coins)** Let $\ell$ be a positive integer, let $m$ be a larger integer, let $G$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$, and let $U_\ell$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$. Some [Boolean circuit](circuits.llms.md#def-boolean-circuit) $C$ has a gap of at least $1/2$ on $G(U_\ell)$, with a [size](circuits.llms.md#def-circuit-size) that is exponential in $\ell$:
>
> $$|C| \le m 2^{\ell + 1}
> \tag{3}$$
>
> The string $G(U_\ell)$ is not $(m 2^{\ell + 1}, 1/2)$-[pseudorandom](#def-pseudorandom-distribution).

> **NOTE:**
>
> *Proof*. Let $C$ output $1$ exactly when its input is one of the values of $G$. $G$ has at most $2^\ell$ values. Build $C$ from $m$ input vertices, a NOT gate on each one, $m - 1$ AND gates for each value of $G$, which test whether the input equals that value, and OR gates that join the tests, one fewer than the number of values. The [size](circuits.llms.md#def-circuit-size) of $C$ is
>
> $$\begin{aligned}
> |C|
> &\le 2m + 2^\ell (m - 1) + (2^\ell - 1) \\
> &= 2m + m 2^\ell - 1 \\
> &\le m 2^\ell + m 2^\ell - 1 &&\text{since } 2 \le 2^\ell \\
> &< m 2^{\ell + 1}.
> \end{aligned}
> \tag{4}$$
>
> $C$ outputs $1$ on every value of $G$, so ${\Pr\mathopen{}\left(C(G(U_\ell)) = 1\right)\mathclose{}} = 1$. It outputs $1$ on at most $2^\ell$ of the $2^m$ strings in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$, so its gap is
>
> $$\begin{aligned}
> 1 - {\Pr\mathopen{}\left(C(U_m) = 1\right)\mathclose{}}
> &\ge 1 - \frac{2^\ell}{2^m} \\
> &\ge 1 - \frac{1}{2} &&\text{since } \ell \le m - 1 \\
> &= \frac{1}{2}.
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> **Example 2 (The bound for a three-bit string)** The string $R$ of [Example 1](#exm-parity-generator) has $m = 3$ bits and comes from a seed of $\ell = 2$ bits. [Proposition 1](#prp-short-seed-distinguished) gives a [Boolean circuit](circuits.llms.md#def-boolean-circuit) of [size](circuits.llms.md#def-circuit-size) at most $3 \cdot 2^3 = 24$ with a gap of at least $1/2$ on $R$. The [circuit](circuits.llms.md#def-boolean-circuit) in [Example 1](#exm-parity-generator) has size $12$, since it uses the pattern in $R$ instead of a list of its values.

> **NOTE:**
>
> **Theorem 1 (Some function of a short seed is pseudorandom)** Let $m$ be a positive integer, let $S$ be an integer that is at least $2$ and at least $m$, let $\varepsilon$ be a positive number, and let $\ell$ be a positive integer with
>
> $$2^\ell \ge \frac{4 S \log_2 S}{\varepsilon^2}.
> \tag{6}$$
>
> Some function $G$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$ makes $G(U_\ell)$ $(S, \varepsilon)$-[pseudorandom](#def-pseudorandom-distribution), where $U_\ell$ is chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$ (adapted from [Arora and Barak 2009](#ref-arora2009computational), exercise 20.2).

> **NOTE:**
>
> *Proof*. Let $K = 2^\ell$. Choose the $K$ values of $G$ [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) and uniformly from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$. We show that this random $G$ has the property with positive probability, so some $G$ has it.
>
> **One [circuit](circuits.llms.md#def-boolean-circuit).** Fix a circuit $C$ with $m$ inputs, and let $p = {\Pr\mathopen{}\left(C(U_m) = 1\right)\mathclose{}}$. Once $G$ is chosen, ${\Pr\mathopen{}\left(C(G(U_\ell)) = 1\right)\mathclose{}}$ is the share $\bar{Z}$ of the $K$ values on which $C$ outputs $1$. This $\bar{Z}$ is an average of $K$ independent variables with values in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ and mean $p$, so by [the two-sided Hoeffding inequality](https://morrison-lab.github.io/pds/limit-theorems.html#cor-hoeffding-two-sided),
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|\bar{Z} - p\right|\mathclose{} \ge \varepsilon\right)\mathclose{}} \le 2 \text{e}^{-2 K \varepsilon^2}.
> \tag{7}$$
>
> **All small circuits.** Circuits that compute the same function have the same gap. By [the count of circuits](circuits.llms.md#eq-shannon-circuit-count), which holds for every positive integer $S$, those of [size](circuits.llms.md#def-circuit-size) at most $S$ compute at most $N = (m + 5)^S S^{2S + 2}$ functions. Since $S$ is at least $m$ and at least $1$, $m + 5 \le 6S$, which is at most $2^3 S$. So
>
> $$\begin{aligned}
> \log_2 (2N)
> &= 1 + S \log_2 (m + 5) + (2S + 2) \log_2 S \\
> &\le 1 + S (3 + \log_2 S) + (2S + 2) \log_2 S \\
> &= (1 + 3S) + (3S + 2) \log_2 S \\
> &\le (1 + 3S) \log_2 S + (3S + 2) \log_2 S &&\text{since } \log_2 S \ge 1 \\
> &= (6S + 3) \log_2 S \\
> &\le 8 S \log_2 S &&\text{since } 3 \le 2S.
> \end{aligned}
> \tag{8}$$
>
> The probability that some circuit of size at most $S$ has a gap of $\varepsilon$ or more is at most the sum over the $N$ functions, which is at most $2 N \text{e}^{-2 K \varepsilon^2}$. This bound is less than $1$, since
>
> $$\begin{aligned}
> \log_{\text{e}} (2N)
> &< \log_2 (2N) &&\text{since } 2N > 1 \text{ and } \text{e}> 2 \\
> &\le 8 S \log_2 S \\
> &\le 2 K \varepsilon^2 &&\text{by the condition on } \ell.
> \end{aligned}
> \tag{9}$$
>
> So with positive probability no circuit of size at most $S$ has a gap of $\varepsilon$ or more.

> **NOTE:**
>
> **Example 3 (Twenty-two coins stretched to 1000 bits)** Take $m = S = 1000$ and $\varepsilon= 1/10$. [Equation 6](#eq-seed-length-condition) asks for
>
> $$2^\ell \ge \frac{4 \cdot 1000 \cdot \log_2 1000}{(1/10)^2} \approx 3.99 \times 10^6.
> \tag{10}$$
>
> Since $2^{21} \approx 2.10 \times 10^6$ and $2^{22} \approx 4.19 \times 10^6$, a seed of $\ell = 22$ bits is enough. So some function stretches $22$ coins to $1000$ bits that no [Boolean circuit](circuits.llms.md#def-boolean-circuit) of [size](circuits.llms.md#def-circuit-size) at most $1000$ tells apart from $1000$ coins with a gap of $1/10$ or more. [Figure 2](#fig-existence-seed-length) shows the seed length for other sizes.
>
> Show code
>
> ``` downlit
> gap <- 1 / 10
> circuit_sizes <- 2^seq(1, log2(1e6), length.out = 400)
> seeds <- tibble::tibble(
>   size = circuit_sizes,
>   length = ceiling(log2(4 * size * log2(size) / gap^2))
> )
>
> ggplot2::ggplot(seeds, ggplot2::aes(x = size, y = length)) +
>   ggplot2::geom_step() +
>   ggplot2::scale_x_log10(labels = scales::label_comma()) +
>   ggplot2::labs(x = "circuit size S", y = "seed length (bits)") +
>   ggplot2::theme_minimal()
> ```
>
> [![A step line against circuit size on a logarithmic axis from 2 to one million. The seed length climbs steadily from 10 to 33 bits.](pseudorandom-generators_files/figure-html/fig-existence-seed-length-1.png)](pseudorandom-generators_files/figure-html/fig-existence-seed-length-1.png "Figure 2: Shortest seed length \ell that Equation 6 allows against the circuit size S, for \varepsilon = 1/10.")
>
> Figure 2: Shortest seed length $\ell$ that [Equation 6](#eq-seed-length-condition) allows against the circuit size $S$, for $\varepsilon = 1/10$.

# 2 Replacing coins with seeds

> **NOTE:**
>
> **Definition 2 (Pseudorandom generator)** Let $S$ be a nondecreasing function from the positive integers to the positive integers. An $S$-pseudorandom generator is a function $G$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^*$ with the following properties for every positive integer $\ell$:
>
> - $G$ maps each *seed* $z \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$ to a string of $S(\ell)$ bits;
> - if $U_\ell$ is chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$, then $G(U_\ell)$ is $(S(\ell)^3, 1/10)$-[pseudorandom](#def-pseudorandom-distribution);
> - some [Turing machine](models-of-computation.llms.md#def-turing-machine), the same one for every $\ell$, [computes](models-of-computation.llms.md#def-tm-computes) $G(z)$ from each $z \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$ in ${O\mathopen{}\left(2^\ell\right)\mathclose{}}$ steps.
>
> The time bound is the one in the source, and the constants $3$ and $1/10$ are a convention (adapted from [Arora and Barak 2009, sec. 20.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 4 (Copying the seed)** Let $G(z) = z$, so $S(\ell) = \ell$. Then $G(U_\ell)$ is $U_\ell$ itself, and the gap of every [Boolean circuit](circuits.llms.md#def-boolean-circuit) on it is $0$. A machine copies $z$ in ${O\mathopen{}\left(2^\ell\right)\mathclose{}}$ steps, so $G$ is an $S$-pseudorandom generator. It stretches nothing, so it saves no coins. The hard part is a generator with $S(\ell) > \ell$.

> **NOTE:**
>
> *Remark 2* (A generator must be computable, but may be slow). [Theorem 1](#thm-pseudorandom-strings-exist) gives a function that fools small [circuits](circuits.llms.md#def-boolean-circuit) from seeds of about $\log_2 S$ bits, but it does not say how to compute that function. A [pseudorandom generator](#def-pseudorandom-generator) must be computable in time ${O\mathopen{}\left(2^\ell\right)\mathclose{}}$. That time is exponential in the seed length, which does not change the exponential time of trying every seed: an algorithm that does so already takes at least $2^\ell$ steps. In cryptography, a pseudorandom generator must run in [polynomial time](p-and-np.llms.md#def-runs-in-time) instead ([Arora and Barak 2009, sec. 20.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Theorem 2 (An algorithm’s coins can be replaced by trying every seed)** Let $L$ be in [BPP](randomized-computation.llms.md#def-class-bpp). There are integers $a \ge 2$ and $k \ge 1$, which depend only on $L$, with the following property for $q(n) = a n^k + a$. Suppose that $G$ is an $S$-pseudorandom generator, and that $\ell(n)$ is a positive integer for each $n$ with
>
> $$S(\ell(n)) \ge q(n) \quad \text{for every } n \ge 0.
> \tag{11}$$
>
> Suppose also that some [Turing machine](models-of-computation.llms.md#def-turing-machine) finds $\ell(n)$ from each input of length $n$ in ${O\mathopen{}\left(2^{b \ell(n)}\right)\mathclose{}}$ steps, for some constant $b$. Then $L$ is in ${\mathrm{DTIME}\mathopen{}\left(2^{c \ell(n)}\right)\mathclose{}}$ for some constant $c$ (adapted from [Arora and Barak 2009, sec. 20.1.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Some [probabilistic Turing machine](randomized-computation.llms.md#def-probabilistic-turing-machine) $M$ [decides](randomized-computation.llms.md#def-bounded-error) $L$ with error at most $1/3$ and [runs in time](randomized-computation.llms.md#def-probabilistic-running-time) $m(n)$, where $m(n)$ is a polynomial with positive integer coefficients.
>
> **Choose** $q$. Let $L'$ be the set of strings $x r$, an input $x$ followed by a [coin string](randomized-computation.llms.md#def-coin-string) $r$ of length $m(|x|)$, with $M(x; r) = 1$. As in [the proof that BPP is in](randomized-computation.llms.md#thm-bpp-in-p-poly) $\mathrm{P}/\mathrm{poly}$, $L'$ is in [P](p-and-np.llms.md#def-class-p), and a [circuit family](circuits.llms.md#def-circuit-family) $D_0, D_1, \dots$ of polynomial [size](circuits.llms.md#def-circuit-size) [decides](circuits.llms.md#def-circuit-family-decides) it. Then $|D_{n + m(n)}|$ is at most a polynomial in $n$. Choose integers $a \ge 2$ and $k \ge 1$ so that $q(n) = a n^k + a$ satisfies, for every $n \ge 0$,
>
> $$q(n) \ge m(n)
> \quad \text{and} \quad
> q(n) \ge |D_{n + m(n)}|.
> \tag{12}$$
>
> **The algorithm.** Let $x$ be an input of length $n$, and write $\ell = \ell(n)$ and $m = m(n)$. By [Equation 11](#eq-seed-long-enough) and [Equation 12](#eq-derandomizing-polynomial), $G$ maps each seed of length $\ell$ to at least $m$ bits. A machine with no coins does the following:
>
> 1.  Compute $m$ and $\ell$.
> 2.  For each seed $z \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$, compute $G(z)$, let $r$ be its first $m$ bits, and simulate $M$ on $x$ with coins $r$ to find $M(x; r)$.
> 3.  Output $1$ if $M(x; r) = 1$ for more than half of the seeds, and $0$ otherwise.
>
> **The answer is right.** Take the [circuit](circuits.llms.md#def-boolean-circuit) $D_{n + m}$, replace its first $n$ input vertices by constant vertices that hold the bits of $x$, and add $S(\ell) - m$ input vertices that no gate reads. Call the result $C$. It has $S(\ell)$ inputs, and it outputs $1$ exactly when $M(x; r) = 1$, where $r$ is the first $m$ bits of its input. By [Equation 11](#eq-seed-long-enough), $S(\ell) \ge q(n)$, which is at least $a$, and so at least $2$. The size of $C$ is
>
> $$\begin{aligned}
> |C|
> &= |D_{n + m}| + S(\ell) - m \\
> &\le q(n) + S(\ell) &&\text{by the choice of } q \\
> &\le 2 S(\ell) &&\text{since } q(n) \le S(\ell) \\
> &\le S(\ell)^3 &&\text{since } S(\ell) \ge 2.
> \end{aligned}
> \tag{13}$$
>
> So $G(U_\ell)$ is [pseudorandom](#def-pseudorandom-distribution) for $C$: the share of seeds with $M(x; r) = 1$ is within $1/10$ of ${\Pr\mathopen{}\left(C(U_{S(\ell)}) = 1\right)\mathclose{}}$. The first $m$ bits of $U_{S(\ell)}$ are $m$ fair coins, so by [the theorem on coin strings](randomized-computation.llms.md#thm-coin-string-probability)
>
> $${\Pr\mathopen{}\left(C(U_{S(\ell)}) = 1\right)\mathclose{}} = {\Pr\mathopen{}\left(M(x) = 1\right)\mathclose{}}.
> \tag{14}$$
>
> - If $x \in L$, this probability is at least $2/3$, so the share of seeds is more than $2/3 - 1/10 = 17/30$, which is more than $1/2$.
> - If $x \notin L$, this probability is at most $1/3$, so the share of seeds is less than $1/3 + 1/10 = 13/30$, which is less than $1/2$.
>
> In both cases the machine gives the right answer.
>
> **The time.** Computing $G(z)$ takes ${O\mathopen{}\left(2^\ell\right)\mathclose{}}$ steps, which is also a bound on the length $S(\ell)$ of $G(z)$. Then $n$ and $m$ are ${O\mathopen{}\left(2^\ell\right)\mathclose{}}$ too, since neither is more than $q(n)$, which is at most $S(\ell)$. So each seed takes ${O\mathopen{}\left(2^\ell\right)\mathclose{}}$ steps, including the simulation of the at most $m$ steps of $M$ and clearing the work tapes. The $2^\ell$ seeds together take ${O\mathopen{}\left(2^{2 \ell}\right)\mathclose{}}$ steps. Computing $m$ takes a number of steps polynomial in $n$, and finding $\ell$ takes ${O\mathopen{}\left(2^{b \ell}\right)\mathclose{}}$ steps. Every part takes ${O\mathopen{}\left(2^{c \ell}\right)\mathclose{}}$ steps if the constant $c$ is large enough.

> **NOTE:**
>
> **Example 5 (A generator with less stretch)** Suppose that an $S$-pseudorandom generator exists with $S(\ell) = \mathopen{}\left\lfloor 2^{\sqrt{\ell}}\right\rfloor\mathclose{}$. Let $\ell(n) = {\mathopen{}\left\lceil\log_2 q(n)\right\rceil\mathclose{}}^2$. Then $S(\ell(n)) = 2^{{\mathopen{}\left\lceil\log_2 q(n)\right\rceil\mathclose{}}}$, which is at least $q(n)$. By [Theorem 2](#thm-generator-derandomizes), each problem in [BPP](randomized-computation.llms.md#def-class-bpp) has a machine with no coins whose number of steps is at most a constant times
>
> $$2^{c \ell(n)} \le 2^{c (\log_2 q(n) + 1)^2}.
> \tag{15}$$
>
> This bound grows faster than every polynomial in $n$, but slower than $2^{n^\delta}$ for every $\delta > 0$.

> **NOTE:**
>
> **Corollary 1 (A generator with exponential stretch makes BPP equal P)** Let $d$ be a positive integer, and let $S(\ell) = \mathopen{}\left\lfloor 2^{\ell / d}\right\rfloor\mathclose{}$. If an $S$-pseudorandom generator exists, then every problem in [BPP](randomized-computation.llms.md#def-class-bpp) is in [P](p-and-np.llms.md#def-class-p):
>
> $$\mathrm{BPP} = \mathrm{P}
> \tag{16}$$
>
> (adapted from [Arora and Barak 2009, sec. 20.1.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. [Every problem in P is in BPP](randomized-computation.llms.md#thm-bpp-between-p-and-exp), so it remains to show that every problem in BPP is in P. Let $L$ be in [BPP](randomized-computation.llms.md#def-class-bpp), and let $q(n) = a n^k + a$ be the polynomial that [Theorem 2](#thm-generator-derandomizes) gives for $L$. That theorem gives $a \ge 2$, so $q(n) \ge 2$. Let
>
> $$\ell(n) = d {\mathopen{}\left\lceil\log_2 q(n)\right\rceil\mathclose{}}.
> \tag{17}$$
>
> This seed length is a positive integer, and $\ell(n) / d$ is an integer, so
>
> $$S(\ell(n)) = 2^{{\mathopen{}\left\lceil\log_2 q(n)\right\rceil\mathclose{}}} \ge q(n).
> \tag{18}$$
>
> A machine finds $\ell(n)$ by counting its input and doing arithmetic, in a number of steps polynomial in $n$. Since $n \le q(n)$ and $q(n) \le 2^{\ell(n)}$, that number is ${O\mathopen{}\left(2^{b \ell(n)}\right)\mathclose{}}$ for some constant $b$. By [Theorem 2](#thm-generator-derandomizes), some machine [decides](p-and-np.llms.md#def-decision-problem) $L$ in ${O\mathopen{}\left(2^{c \ell(n)}\right)\mathclose{}}$ steps for some positive constant $c$, and
>
> $$\begin{aligned}
> 2^{c \ell(n)}
> &= 2^{c d {\mathopen{}\left\lceil\log_2 q(n)\right\rceil\mathclose{}}} \\
> &\le 2^{c d (\log_2 q(n) + 1)} &&\text{since } {\mathopen{}\left\lceil t\right\rceil\mathclose{}} \le t + 1 \\
> &= (2 q(n))^{c d}.
> \end{aligned}
> \tag{19}$$
>
> This power of $2 q(n)$ is at most a polynomial in $n$, so $L$ is in [P](p-and-np.llms.md#def-class-p).

> **NOTE:**
>
> **Example 6 (Fewer seeds than coin strings)** Suppose an algorithm tosses $m$ coins, and a [generator](#def-pseudorandom-generator) with $S(\ell) = \mathopen{}\left\lfloor 2^{\ell / 4}\right\rfloor\mathclose{}$ is available. For $m = 1024 = 2^{10}$, a seed of $\ell = 40$ bits gives $2^{40 / 4} = 1024$ bits. Trying every seed takes $2^{40}$ runs, about a trillion, while trying every [coin string](randomized-computation.llms.md#def-coin-string) takes $2^{1024}$. [Figure 3](#fig-seeds-vs-coins) compares the two exponents for other values of $m$. For fewer than $16$ coins the seeds are no saving: the seed is longer than the coin string it replaces. This comparison covers only the number of coins. [Theorem 2](#thm-generator-derandomizes) asks for more: the output must also be at least as long as the [size](circuits.llms.md#def-circuit-size) of a [circuit](circuits.llms.md#def-boolean-circuit) for the algorithm.
>
> Show code
>
> ``` downlit
> coin_counts <- 2:128
> runs <- tibble::tibble(
>   coins = rep(coin_counts, times = 2),
>   method = rep(c("coin strings", "seeds"), each = length(coin_counts)),
>   exponent = c(coin_counts, ceiling(4 * log2(coin_counts)))
> )
>
> ggplot2::ggplot(
>   runs,
>   ggplot2::aes(x = coins, y = exponent, linetype = method)
> ) +
>   ggplot2::geom_line() +
>   ggplot2::scale_linetype_manual(
>     values = c("coin strings" = "dashed", "seeds" = "solid")
>   ) +
>   ggplot2::labs(
>     x = "number of coins m",
>     y = "log2(number of runs)",
>     linetype = "try every"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two lines against the number of coins, from 2 to 128. The dashed line for coin strings rises straight from 2 to 128. The solid line for seeds climbs in steps from 4 to 28, above the dashed line for few coins and far below it for many.](pseudorandom-generators_files/figure-html/fig-seeds-vs-coins-1.png)](pseudorandom-generators_files/figure-html/fig-seeds-vs-coins-1.png "Figure 3: Base-2 logarithm of the number of runs needed to try every coin string of m bits (dashed) or every seed of the shortest length \ell with \mathopen{}\left\lfloor 2^{\ell / 4}\right\rfloor\mathclose{} \ge m (solid).")
>
> Figure 3: Base-2 logarithm of the number of runs needed to try every coin string of $m$ bits (dashed) or every seed of the shortest length $\ell$ with $\mathopen{}\left\lfloor 2^{\ell / 4}\right\rfloor\mathclose{} \ge m$ (solid).

# 3 Generators from hard functions

> **NOTE:**
>
> **Definition 3 (Average-case hardness)** Let $n$ be a positive integer, let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, and let $U_n$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. The **average-case hardness** $\mathrm{H}_{\mathrm{avg}}(f)$ is the largest positive integer $H$ such that
>
> $${\Pr\mathopen{}\left(C(U_n) = f(U_n)\right)\mathclose{}} < \frac{1}{2} + \frac{1}{H}
> \tag{20}$$
>
> for every [Boolean circuit](circuits.llms.md#def-boolean-circuit) $C$ with $n$ inputs and [size](circuits.llms.md#def-circuit-size) at most $H$ ([Arora and Barak 2009, sec. 20.1.2](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 7 (The average-case hardness of exclusive or)** Let $f(x_1, x_2)$ be the [exclusive or](circuits.llms.md#exm-xor-circuit) of two bits. Its [average-case hardness](#def-average-case-hardness) is $3$.
>
> - A [Boolean circuit](circuits.llms.md#def-boolean-circuit) of [size](circuits.llms.md#def-circuit-size) $2$ with two inputs has only its input vertices, so it outputs $x_1$ or $x_2$, which equals $f$ on half of the inputs.
> - A [circuit](circuits.llms.md#def-boolean-circuit) of size $3$ has one more vertex. The best choice is an OR gate, which equals $f$ on every input except $11$, so on a share $3/4$ of the inputs.
> - $H = 3$ satisfies [Equation 20](#eq-average-case-hardness), since $3/4 < 1/2 + 1/3$.
> - No larger $H$ satisfies it. The OR gate is still allowed, and the bound is at most $1/2 + 1/4$, which is $3/4$.
>
> [Figure 4](#fig-xor-hardness) shows the comparison for each $H$.
>
> Show code
>
> ``` downlit
> sizes <- 2:8
> agreement <- tibble::tibble(
>   size = sizes,
>   best = c(1 / 2, 3 / 4, 3 / 4, 3 / 4, 1, 1, 1),
>   bound = 1 / 2 + 1 / sizes
> )
>
> ggplot2::ggplot(agreement, ggplot2::aes(x = size)) +
>   ggplot2::geom_line(ggplot2::aes(y = bound)) +
>   ggplot2::geom_point(ggplot2::aes(y = best), size = 3) +
>   ggplot2::scale_x_continuous(breaks = sizes) +
>   ggplot2::labs(
>     x = "largest circuit size allowed, H",
>     y = "probability of a right answer"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Points and a falling line against H from 2 to 8. The point is below the line at H equal to 2 and 3, on the line at 4, and above it from 5 on.](pseudorandom-generators_files/figure-html/fig-xor-hardness-1.png)](pseudorandom-generators_files/figure-html/fig-xor-hardness-1.png "Figure 4: Largest probability that a circuit of size at most H equals the exclusive or of two fair coins (points), and the bound 1/2 + 1/H (line). The average-case hardness is the largest H with its point below the line.")
>
> Figure 4: Largest probability that a circuit of size at most $H$ equals the exclusive or of two fair coins (points), and the bound $1/2 + 1/H$ (line). The average-case hardness is the largest $H$ with its point below the line.

> **NOTE:**
>
> *Remark 3* (Every function has an average-case hardness). $H = 1$ always satisfies [Equation 20](#eq-average-case-hardness), since no probability reaches $3/2$. Large values of $H$ fail: [some circuit computes](circuits.llms.md#thm-every-function-has-circuit) $f$ on every input, and once $H \ge 2$ is at least the [size](circuits.llms.md#def-circuit-size) of that circuit, its probability $1$ is not less than $1/2 + 1/H$. So a largest $H$ exists. Guessing a fixed bit is right on at least half of the inputs for one of the two bits, so [average-case hardness](#def-average-case-hardness) measures how little a small circuit gains over guessing.

> **NOTE:**
>
> **Theorem 3 (Adding one hard bit to a uniform seed gives a pseudorandom string)** Let $\ell$ be a positive integer, let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ with [average-case hardness](#def-average-case-hardness) $H \ge 2$, and let $U_\ell$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$. The string of $\ell + 1$ bits
>
> $$G(U_\ell) = U_\ell \, f(U_\ell),
> \tag{21}$$
>
> which is $U_\ell$ followed by the bit $f(U_\ell)$, is $(H - 1, 1/H)$-[pseudorandom](#def-pseudorandom-distribution) (adapted from [Arora and Barak 2009, sec. 20.2.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Suppose it is not. Then some [Boolean circuit](circuits.llms.md#def-boolean-circuit) $C$ with $\ell + 1$ inputs and [size](circuits.llms.md#def-circuit-size) at most $H - 1$ has a gap of at least $1/H$ on $G(U_\ell)$. We turn $C$ into a Boolean circuit of size at most $H$ that computes $f$ too often.
>
> **The gap.** Let $U$ denote $U_\ell$, and let
>
> $$p_1 = {\Pr\mathopen{}\left(C(U \, f(U)) = 1\right)\mathclose{}}
> \quad \text{and} \quad
> p_0 = {\Pr\mathopen{}\left(C(U \, (1 - f(U))) = 1\right)\mathclose{}}.
> \tag{22}$$
>
> A string of $\ell + 1$ fair coins is $U$ followed by a fair coin $B$ that is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $U$. That coin equals $f(U)$ with probability $1/2$ and $1 - f(U)$ with probability $1/2$, whatever $U$ is, so the gap of $C$ is
>
> $$\mathopen{}\left|p_1 - \frac{p_1 + p_0}{2}\right|\mathclose{} = \frac{\mathopen{}\left|p_1 - p_0\right|\mathclose{}}{2} \ge \frac{1}{H}.
> \tag{23}$$
>
> **The guess.** Suppose first that $p_1 \ge p_0$. Guess $f(U)$ as follows: toss $B$, and guess $B$ if $C(U \, B) = 1$ and $1 - B$ if $C(U \, B) = 0$. When $B = f(U)$, the guess is right if $C$ outputs $1$. When $B = 1 - f(U)$, the guess is right if $C$ outputs $0$. So the guess is right with probability
>
> $$\begin{aligned}
> \frac{1}{2} p_1 + \frac{1}{2} (1 - p_0)
> &= \frac{1}{2} + \frac{p_1 - p_0}{2} \\
> &\ge \frac{1}{2} + \frac{1}{H}.
> \end{aligned}
> \tag{24}$$
>
> If instead $p_1 < p_0$, make the opposite guess each time. It is right with probability $1/2 + (p_0 - p_1) / 2$, which is at least $1/2 + 1/H$ as well.
>
> **Fixing the coin.** The probability that the guess is right is the average of the probabilities given each of the two values of $B$. So for one fixed value $\beta$ of $B$ the guess is right with probability at least $1/2 + 1/H$. With $B = \beta$ fixed, the guess is $C(U \, \beta)$ or its negation. Replacing the last input vertex of $C$ by a constant vertex that holds $\beta$ keeps its size, and a NOT gate adds $1$. So a [circuit](circuits.llms.md#def-boolean-circuit) of size at most $(H - 1) + 1 = H$ equals $f(U)$ with probability at least $1/2 + 1/H$. This contradicts [Equation 20](#eq-average-case-hardness), so $G(U_\ell)$ is $(H - 1, 1/H)$-pseudorandom.

> **NOTE:**
>
> **Example 8 (A seed of 200 bits)** Suppose that a function $f$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{200}$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ has [average-case hardness](#def-average-case-hardness) $H = 2^{20}$, about a million. By [Theorem 3](#thm-one-hard-bit), the $201$ bits $U_{200} \, f(U_{200})$ are $(2^{20} - 1, 2^{-20})$-[pseudorandom](#def-pseudorandom-distribution). So a [Boolean circuit](circuits.llms.md#def-boolean-circuit) needs a [size](circuits.llms.md#def-circuit-size) of about a million before its gap on them can reach about one in a million.
>
> The theorem says nothing when $H$ is small. For the function in [Example 7](#exm-xor-hardness), it covers only the [circuits](circuits.llms.md#def-boolean-circuit) of size at most $2$. No circuit that small has three inputs.

> **NOTE:**
>
> **Theorem 4 (Hard problems make coins unnecessary)** Let $L$ be a [decision problem](p-and-np.llms.md#def-decision-problem) in ${\mathrm{DTIME}\mathopen{}\left(2^{c n}\right)\mathclose{}}$ for some positive constant $c$, and let $d$ be a positive integer. Suppose that for every positive integer $n$, no [Boolean circuit](circuits.llms.md#def-boolean-circuit) of [size](circuits.llms.md#def-circuit-size) at most $2^{n / d}$ [computes](circuits.llms.md#def-circuit-computes) the function that maps each $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathbb{1}\mathopen{}\left(x \in L\right)\mathclose{}}$. Then [BPP](randomized-computation.llms.md#def-class-bpp) equals [P](p-and-np.llms.md#def-class-p):
>
> $$\mathrm{BPP} = \mathrm{P}
> \tag{25}$$
>
> (adapted from [Arora and Barak 2009, sec. 20.1.2](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 9 (3SAT is believed to be hard enough)** **3SAT** is [SAT](reductions.llms.md#def-sat) for formulas that are an AND of clauses, each an OR of at most three variables or negated variables. A machine that tries every assignment solves it in exponential time. Arora and Barak find it reasonable to believe that the [Boolean circuits](circuits.llms.md#def-boolean-circuit) that solve it need exponential [size](circuits.llms.md#def-circuit-size) ([Arora and Barak 2009, sec. 20.1.2](#ref-arora2009computational)). If they are right, then [Theorem 4](#thm-hardness-derandomizes) gives that [BPP](randomized-computation.llms.md#def-class-bpp) equals [P](p-and-np.llms.md#def-class-p).

> **NOTE:**
>
> *Remark 4* (The proof stretches one hard bit to many). [Theorem 3](#thm-one-hard-bit) stretches a seed by one bit. The proof of [Theorem 4](#thm-hardness-derandomizes) needs exponentially many bits, and Arora and Barak ([2009, sec. 20.2](#ref-arora2009computational) and chapter 19) give it in two steps:
>
> - They start from a function that no small [circuit](circuits.llms.md#def-boolean-circuit) computes correctly on all inputs, and turn it into one with large [average-case hardness](#def-average-case-hardness).
> - They evaluate that function on many overlapping pieces of one seed, chosen so that any two pieces share few bits. This construction is the Nisan–Wigderson [generator](#def-pseudorandom-generator).
>
> The resulting generator satisfies the condition of [Corollary 1](#cor-strong-generator-bpp-is-p) for some $d$.

> **NOTE:**
>
> *Remark 5* (The lower bounds are not proved). As of 2009, no one had proved lower bounds strong enough for [Theorem 4](#thm-hardness-derandomizes). Arora and Barak report that the condition is widely believed, and that most researchers therefore believe that [BPP](randomized-computation.llms.md#def-class-bpp) equals [P](p-and-np.llms.md#def-class-p) ([Arora and Barak 2009, chap. 20](#ref-arora2009computational)). Lower bounds cannot be avoided altogether: a proof that BPP equals P would itself give a lower bound, either for [Boolean circuits](circuits.llms.md#def-boolean-circuit) or for [arithmetic circuits](https://en.wikipedia.org/wiki/Arithmetic_circuit_complexity), which add and multiply numbers ([Arora and Barak 2009, sec. 20.4](#ref-arora2009computational)).

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (Writing the seed twice)** Let $\ell$ be a positive integer, let $U_\ell$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^\ell$, and let $R$ be the string $U_\ell \, U_\ell$ of $2 \ell$ bits.
>
> Show that $R$ is not $(2 \ell + 5, 1/2)$-[pseudorandom](#def-pseudorandom-distribution).

> **NOTE:**
>
> *Solution 1*. Let $C$ be the [Boolean circuit](circuits.llms.md#def-boolean-circuit) with $2 \ell$ inputs that outputs $1$ when its inputs $x_1$ and $x_{\ell + 1}$ are equal. Two bits are equal exactly when their exclusive or is $0$, so $C$ is [the circuit for exclusive or](circuits.llms.md#exm-xor-circuit), which has 4 gates, followed by a NOT gate. With its $2 \ell$ input vertices, the [size](circuits.llms.md#def-circuit-size) of $C$ is $2 \ell + 5$.
>
> In $R$, bits $1$ and $\ell + 1$ are both the first bit of $U_\ell$, so $C$ outputs $1$ with probability $1$. In a string of $2 \ell$ fair coins, two different bits are equal with probability $1/2$. So the gap of $C$ is
>
> $$\mathopen{}\left|{\Pr\mathopen{}\left(C(R) = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(C(U_{2 \ell}) = 1\right)\mathclose{}}\right|\mathclose{} = \mathopen{}\left|1 - \frac{1}{2}\right|\mathclose{} = \frac{1}{2},
> \tag{26}$$
>
> which is not less than $1/2$.

> **NOTE:**
>
> **Exercise 2 (Keeping only the first bits)** Let $R$ be a random string of $m$ bits that is $(S, \varepsilon)$-[pseudorandom](#def-pseudorandom-distribution), let $k$ be a positive integer with $k < m$, and suppose that $S > m - k$. Let $R'$ be the first $k$ bits of $R$.
>
> Show that $R'$ is $(S - (m - k), \varepsilon)$-pseudorandom.

> **NOTE:**
>
> *Solution 2*. Let $C'$ be a [Boolean circuit](circuits.llms.md#def-boolean-circuit) with $k$ inputs and [size](circuits.llms.md#def-circuit-size) at most $S - (m - k)$. Add $m - k$ input vertices that no gate reads, and call the result $C$. It has $m$ inputs and size at most $S$, and its output is the output of $C'$ on the first $k$ bits. So ${\Pr\mathopen{}\left(C(R) = 1\right)\mathclose{}} = {\Pr\mathopen{}\left(C'(R') = 1\right)\mathclose{}}$. The first $k$ of $m$ fair coins are $k$ fair coins, so ${\Pr\mathopen{}\left(C(U_m) = 1\right)\mathclose{}} = {\Pr\mathopen{}\left(C'(U_k) = 1\right)\mathclose{}}$. Therefore
>
> $$\mathopen{}\left|{\Pr\mathopen{}\left(C'(R') = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(C'(U_k) = 1\right)\mathclose{}}\right|\mathclose{}
> = \mathopen{}\left|{\Pr\mathopen{}\left(C(R) = 1\right)\mathclose{}} - {\Pr\mathopen{}\left(C(U_m) = 1\right)\mathclose{}}\right|\mathclose{}
> < \varepsilon,
> \tag{27}$$
>
> where the last step holds because $R$ is $(S, \varepsilon)$-[pseudorandom](#def-pseudorandom-distribution).

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, secs. 20.1 and 20.2](#ref-arora2009computational)): [pseudorandom generators](pseudorandom-generators.llms.md#def-pseudorandom-generator), [replacing coins with seeds](pseudorandom-generators.llms.md#thm-generator-derandomizes), and [functions that are hard on average](pseudorandom-generators.llms.md#def-average-case-hardness). A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Back to top
