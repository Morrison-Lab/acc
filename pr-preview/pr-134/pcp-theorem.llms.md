# The PCP theorem

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 02:54:18 (PST)

A reader usually checks a proof line by line, because one wrong line can hide anywhere. The [PCP theorem](#thm-pcp) says that proofs of [NP](p-and-np.llms.md#def-class-np) statements can be written in another way: a [verifier](#def-pcp-verifier) that tosses a few coins and reads a constant number of [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) finds a false proof at least half the time. This page states the theorem, and proves [a version with very long proofs](#thm-np-long-proofs) from [a test for linear functions](#thm-linearity-test).

# 1 Checking a proof in a few places

> **NOTE:**
>
> **Definition 1 (Verifier that reads a few bits)** Let $L$ be a [decision problem](p-and-np.llms.md#def-decision-problem), and let $r$ and $q$ be functions from the [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) to the nonnegative real numbers. An $(r, q)$-verifier for $L$ is an [algorithm](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm) $V$ that gets an input $x$ of $n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and can look up single bits of a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $\pi$, the *proof*. Its [running time](randomized-computation.llms.md#def-probabilistic-running-time) is at most a polynomial in $n$, however long $\pi$ is:
>
> - It draws at most $r(n)$ bits [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice).
> - From $x$ and those bits, it computes at most $q(n)$ positions.
> - It reads the bits of $\pi$ at those positions, and accepts or rejects.
>
> Let $V^{\pi}(x) = 1$ denote that it accepts. An input in $L$ has a proof that is always accepted, and an input outside $L$ has none that is accepted more than half the time:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(V^{\pi}(x) = 1\right)\mathclose{}} &= 1 &&\text{for some } \pi, \text{ if } x \in L, \\
> {\Pr\mathopen{}\left(V^{\pi}(x) = 1\right)\mathclose{}} &\le \frac{1}{2} &&\text{for every } \pi, \text{ if } x \notin L
> \end{aligned}
> \tag{1}$$
>
> ([Wikipedia contributors 2026](#ref-wikipedia_pcp); adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).
>
> A position past the end of $\pi$ holds a $0$.

> **NOTE:**
>
> **Example 1 (Reading one clause of a formula)** Take a [formula](reductions.llms.md#def-sat) that is an AND of $m$ clauses, each an OR of three variables or negated variables. The proof $\pi$ lists a value for every variable. A [verifier](#def-pcp-verifier) draws one clause, reads its three values, and accepts if they make the clause true.
>
> - If the formula can be made true, some $\pi$ is always accepted.
> - If not, every $\pi$ fails at least one clause, so the verifier rejects with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1/m$.
>
> No better bound holds. On three variables there are eight clauses, one for each choice of negations, and every assignment fails exactly one of the eight. [Figure 1](#fig-read-one-clause) repeats the check. With $1000$ clauses it can take $693$ rounds to reject half the time, which is $3 \cdot 693 = 2079$ reads.
>
> Show code
>
> ``` downlit
> grid <- tidyr::expand_grid(rounds = 0:100, clauses = c(8, 100, 1000))
> acceptance <- dplyr::mutate(
>   grid,
>   accepted = (1 - 1 / clauses)^rounds,
>   clauses = factor(clauses)
> )
>
> ggplot2::ggplot(acceptance, ggplot2::aes(rounds, accepted)) +
>   ggplot2::geom_line(
>     ggplot2::aes(color = clauses, linetype = clauses), linewidth = 1
>   ) +
>   ggplot2::geom_hline(yintercept = 1 / 2, color = "gray50") +
>   ggplot2::labs(
>     x = "number of rounds", y = "probability of acceptance",
>     color = "number of clauses, m", linetype = "number of clauses, m"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Three falling curves of acceptance probability against rounds. With 8 clauses the curve is below one half after 6 rounds. With 100 clauses it is below one half after 69 rounds. With 1000 clauses it is still above 0.9 after 100 rounds.](pcp-theorem_files/figure-html/fig-read-one-clause-1.png)](pcp-theorem_files/figure-html/fig-read-one-clause-1.png "Figure 1: Probability of accepting a proof that fails one clause, after several clauses are drawn.")
>
> Figure 1: Probability of accepting a proof that fails one clause, after several clauses are drawn.

> **NOTE:**
>
> **Definition 2 (Class PCP)** Let $r$ and $q$ be functions from the [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) to the nonnegative real numbers. The class **PCP**$(r, q)$, for *probabilistically checkable proofs*, holds each [decision problem](p-and-np.llms.md#def-decision-problem) $L$ for which some constant $c$ gives a [verifier](#def-pcp-verifier) that draws at most $c \cdot r(n)$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads at most $c \cdot q(n)$ bits:
>
> $$L \in \text{PCP}(r, q)
> \quad \text{if} \quad
> L \text{ has a } (c r, c q)\text{-verifier}
> \tag{2}$$
>
> ([Wikipedia contributors 2026](#ref-wikipedia_pcp); adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 2 (Two familiar classes)**  
>
> - A [verifier](#def-pcp-verifier) that draws nothing and reads nothing gets no help from the proof. It never errs, because its answer has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0$ or $1$. So $\text{PCP}(0, 0)$ is [the class P](p-and-np.llms.md#def-class-p).
> - A verifier that draws nothing and reads polynomially many [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) reads a [certificate](p-and-np.llms.md#def-class-np). So each problem in [NP](p-and-np.llms.md#def-class-np) is in $\text{PCP}(0, n^k)$ for some $k$.

> **NOTE:**
>
> **Theorem 1 (Logarithmic randomness and constant reading stay inside NP)** Every [decision problem](p-and-np.llms.md#def-decision-problem) in [PCP](#def-class-pcp)$(\log_2 n, 1)$ is in [NP](p-and-np.llms.md#def-class-np):
>
> $$\text{PCP}(\log_2 n, 1) \subseteq \mathrm{NP}
> \tag{3}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $V$ be the [verifier](#def-pcp-verifier) of a problem $L$, which draws at most $c \log_2 n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads at most $c$ bits. Its number $N$ of different draws is then at most a polynomial:
>
> $$\begin{aligned}
> N &\le 2^{c \log_2 n} \\
> &= n^c.
> \end{aligned}
> \tag{4}$$
>
> Over all of them it reads at most $c n^c$ positions of the proof. Let the [certificate](p-and-np.llms.md#def-class-np) list the bits at those positions. A checker runs $V$ on every draw, with the listed bits, and accepts if $V$ accepts every time. It takes [polynomial time](p-and-np.llms.md#def-runs-in-time).
>
> - If $x \in L$, then some proof is always accepted, and its bits form a certificate.
> - If $x \notin L$, fill the other positions of any list with $0$. At least half of the draws reject that proof, so the checker rejects the list.

> **NOTE:**
>
> **Example 3 (A checker that tries every draw)** Take a [verifier](#def-pcp-verifier) that draws $3 \log_2 n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads $5$. For an input of $n = 1000$ bits, it has at most $1000^3 = 10^9$ different draws, so the [certificate](p-and-np.llms.md#def-class-np) lists at most $5 \cdot 10^9$ bits. A computer can run the verifier on every draw. If it drew $n$ bits instead, there would be $2^{1000}$ draws, far too many to try.

> **NOTE:**
>
> **Theorem 2 (PCP theorem: every NP proof can be checked by reading a constant number of bits)** The problems in [NP](p-and-np.llms.md#def-class-np) are exactly those with a [verifier](#def-pcp-verifier) that draws ${O\mathopen{}\left(\log n\right)\mathclose{}}$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads a constant number of bits of the proof:
>
> $$\mathrm{NP}= \text{PCP}(\log_2 n, 1)
> \tag{5}$$
>
> ([Arora and Safra 1998](#ref-arora1998probabilistic); [Arora et al. 1998](#ref-arora1998proof)).

> **NOTE:**
>
> **Example 4 (A formula a thousand times longer needs no more reads)** [SAT](reductions.llms.md#def-sat) is in [NP](p-and-np.llms.md#def-class-np), so [Theorem 2](#thm-pcp) gives it a [verifier](#def-pcp-verifier). For some constants $c$ and $q$, it draws at most $c \log_2 n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads at most $q$ bits, where $n$ is the length of the [formula](reductions.llms.md#def-sat). Compare a formula of length $10^3$ with one of length $10^6$:
>
> - The bound on the reads is $q$ for both.
> - The bound on the draws only doubles, because $\log_2 10^6 = 2 \log_2 10^3$.
> - The usual [certificate](p-and-np.llms.md#def-class-np) is a value for every variable. A checker of that certificate reads all the values, and a longer formula can have a thousand times as many.

> **NOTE:**
>
> *Remark 1* (Proofs can be rewritten to spread out every error). One direction of [Theorem 2](#thm-pcp) is [Theorem 1](#thm-pcp-log-in-np). The other direction says that every [certificate](p-and-np.llms.md#def-class-np) can be rewritten as a proof of polynomial length, in which [reading one clause at a time](#exm-read-one-clause) is no longer the best check. However someone writes a proof of a false statement, at least half of the [verifier](#def-pcp-verifier)’s draws then find a mistake. Dinur ([2007](#ref-dinur2007pcp)) gives a short proof of this direction, which this page leaves out. [A later section](#sec-long-proofs) proves a weaker result with a very long proof.

# 2 Linear functions of bits

> **NOTE:**
>
> **Definition 3 (Linear function of bits)** Let $n$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $x \oplus y$ denote the [exclusive or](circuits.llms.md#exm-xor-circuit) of two [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit) by bit. A function $f$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ is **linear over the bits** if it turns an exclusive or of inputs into an exclusive or of values:
>
> $$f(x \oplus y) = f(x) \oplus f(y)
> \quad \text{for all } x, y \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \tag{6}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 5 (AND of two bits is not linear)** [Table 1](#tbl-linear-bit-function) lists the four [linear functions](#def-linear-bit-function) of two [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and one other function.
>
> | input $x$        |  00 |  01 |  10 |  11 |
> |:-----------------|----:|----:|----:|----:|
> | zero             |   0 |   0 |   0 |   0 |
> | $x_1$            |   0 |   0 |   1 |   1 |
> | $x_2$            |   0 |   1 |   0 |   1 |
> | $x_1 \oplus x_2$ |   0 |   1 |   1 |   0 |
> | $x_1$ AND $x_2$  |   0 |   0 |   0 |   1 |
>
> Table 1: Values of five functions of $x = x_1 x_2$.
>
> The last one breaks [Equation 6](#eq-linear-bit-function) at $x = 01$ and $y = 10$: its value at $x \oplus y = 11$ is $1$, and its values at $x$ and $y$ are both $0$.

> **NOTE:**
>
> **Proposition 1 (Every linear function of bits is a dot product)**  
>
> A function $f$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ is [linear over the bits](#def-linear-bit-function) if and only if some $u \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ gives its values by a dot product modulo $2$:
>
> $$\begin{aligned}
> f(x) &= u \cdot x \\
> &= u_1 x_1 \oplus \cdots \oplus u_n x_n
> \quad \text{for all } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \end{aligned}
> \tag{7}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. A dot product is linear, because $u_i (x_i \oplus y_i) = u_i x_i \oplus u_i y_i$ for each $i$.
>
> Now let $f$ be linear. Let $e_i$ be the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) whose only $1$ is in place $i$, and let $u_i = f(e_i)$. Each $x$ is the [exclusive or](circuits.llms.md#exm-xor-circuit) of the $e_i$ with $x_i = 1$. Apply [Equation 6](#eq-linear-bit-function) once for each of them: $f(x)$ is the exclusive or of the $u_i$ with $x_i = 1$, which is $u \cdot x$.

> **NOTE:**
>
> *Remark 2* (The values of a linear function form a codeword). The list of all $2^n$ values $u \cdot x$ is the [Hadamard codeword](https://morrison-lab.github.io/itds/error-correcting-codes.html#def-hadamard-code) of $u$. So a [verifier](#def-pcp-verifier) that receives a list of $2^n$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) can ask whether it is close to a codeword, and which $u$ it encodes. The next results answer both questions with a few reads.

> **NOTE:**
>
> **Proposition 2 (Two linear functions differ on half of the strings)** Let $u$ and $v$ be different [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, and let $X$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. Then the [dot products](#prp-linear-bit-functions) with $u$ and with $v$ differ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) one half:
>
> $${\Pr\mathopen{}\left(u \cdot X \ne v \cdot X\right)\mathclose{}} = \frac{1}{2}
> \tag{8}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Let $w = u \oplus v$. The [exclusive or](circuits.llms.md#exm-xor-circuit) of the two dot products is $w \cdot X$. So they differ on the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) whose dot product with $w$ is $1$. The string $w$ has a $1$ in some place $i$. Let $e_i$ be the string whose only $1$ is in place $i$, and pair each string $x$ with $x \oplus e_i$:
>
> $$w \cdot (x \oplus e_i) = w \cdot x \oplus 1.
> \tag{9}$$
>
> So exactly one string of each pair has dot product $1$ with $w$.

> **NOTE:**
>
> **Example 6 (All linear functions of three bits)** [Figure 2](#fig-half-the-strings) shows the [dot products](#prp-linear-bit-functions) of all pairs of [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of three [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Each row is one [linear function](#def-linear-bit-function). The row of $101$, for example, holds $x_1 \oplus x_3$. Any two rows differ in exactly four of the eight columns, as [Proposition 2](#prp-half-the-strings) says.
>
> Show code
>
> ``` downlit
> string_bits <- as.matrix(expand.grid(0:1, 0:1, 0:1))[, 3:1]
> string_names <- apply(string_bits, 1, paste, collapse = "")
> dot_products <- tibble::tibble(
>   u = rep(string_names, each = 8),
>   x = rep(string_names, times = 8),
>   value = as.vector(string_bits %*% t(string_bits)) %% 2
> )
>
> ggplot2::ggplot(dot_products, ggplot2::aes(x, u)) +
>   ggplot2::geom_tile(ggplot2::aes(fill = factor(value)), color = "gray") +
>   ggplot2::scale_fill_manual(values = c("white", "black")) +
>   ggplot2::scale_y_discrete(limits = rev) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(
>     x = "input string, x", y = "linear function, u", fill = "value"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![A grid of 8 rows and 8 columns. The row and the column of 000 are all white. Every other row and column has four black and four white squares.](pcp-theorem_files/figure-html/fig-half-the-strings-1.png)](pcp-theorem_files/figure-html/fig-half-the-strings-1.png "Figure 2: Dot products modulo 2 of the strings of three bits. A black square is a 1.")
>
> Figure 2: Dot products modulo $2$ of the strings of three bits. A black square is a $1$.

> **NOTE:**
>
> **Theorem 3 (Three reads are enough to test whether a function is nearly linear)** Let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ that differs from every [linear function](#def-linear-bit-function) on at least a share $\delta$ of the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string). Let $X$ and $Y$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) and [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. Then the test of [Equation 6](#eq-linear-bit-function) at $X$ and $Y$ fails with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $\delta$:
>
> $${\Pr\mathopen{}\left(f(X) \oplus f(Y) \ne f(X \oplus Y)\right)\mathclose{}} \ge \delta
> \tag{10}$$
>
> ([Blum et al. 1993](#ref-blum1993self); [Bellare et al. 1996](#ref-bellare1996linearity)).

> **NOTE:**
>
> *Proof*. **Signs.** Let $F(x) = (-1)^{f(x)}$. For each $u \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, let $s_u(x) = (-1)^{u \cdot x}$. An [exclusive or](circuits.llms.md#exm-xor-circuit) of [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) becomes a product of signs. In particular, $s_u(x) \, s_v(x) = s_{u \oplus v}(x)$.
>
> **Averages of products of signs.** If $u \ne v$, then $s_{u \oplus v}(X)$ is $1$ or $-1$ with equal [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability), by [Proposition 2](#prp-half-the-strings). So the [expectation](https://morrison-lab.github.io/pds/expectation.html#def-expectation) of $s_u(X) \, s_v(X)$ is $1$ if $u = v$, and $0$ otherwise. With ${\mathbb{E}\mathopen{}\left[g(X) h(X)\right]\mathclose{}}$ as the [inner product](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#def-inner-product) of two functions $g$ and $h$, the $2^n$ functions $s_u$ are [orthonormal](https://morrison-lab.github.io/lads/linear-algebra-orthogonality.html#def-orthonormal-vectors). The real functions on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ form a [vector space](https://morrison-lab.github.io/lads/linear-algebra-subspaces.html#def-vector-space) with $2^n$ [dimensions](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-dimension), so the $s_u$ are a [basis](https://morrison-lab.github.io/lads/linear-algebra-bases.html#def-basis) of it:
>
> $$F(x) = \sum_{u} a_u s_u(x),
> \quad \text{where } a_u = {\mathbb{E}\mathopen{}\left[F(X) s_u(X)\right]\mathclose{}}.
> \tag{11}$$
>
> **Two facts about the coefficients.** The product $F(X) s_u(X)$ is $-1$ where $f$ differs from the [linear function](#prp-linear-bit-functions) of $u$, and $1$ elsewhere. So its expectation is
>
> $$\begin{aligned}
> a_u &= 1 - 2 {\Pr\mathopen{}\left(f(X) \ne u \cdot X\right)\mathclose{}} \\
> &\le 1 - 2 \delta.
> \end{aligned}
> \tag{12}$$
>
> And $F(X)^2$ is always $1$. Its expectation is the sum of the squared coefficients, because the $s_u$ are orthonormal:
>
> $$\sum_{u} a_u^2 = 1.
> \tag{13}$$
>
> **The test.** The product $F(X) F(Y) F(X \oplus Y)$ is $1$ if the test passes, and $-1$ if it fails. Expand each factor by [Equation 11](#eq-linearity-test-expansion). Each term is a coefficient times $s_u(X) \, s_v(Y) \, s_w(X \oplus Y)$, which equals $s_{u \oplus w}(X) \, s_{v \oplus w}(Y)$. Its expectation is $1$ if $u$, $v$, and $w$ are all equal, and $0$ otherwise. So only the cubes remain:
>
> $$\begin{aligned}
> 1 - 2 {\Pr\mathopen{}\left(\text{fails}\right)\mathclose{}}
> &= {\mathbb{E}\mathopen{}\left[F(X) F(Y) F(X \oplus Y)\right]\mathclose{}} &&\text{(signs)} \\
> &= \sum_{u} a_u^3 &&\text{(expand)} \\
> &\le (1 - 2 \delta) \sum_{u} a_u^2 &&\text{(bound)} \\
> &= 1 - 2 \delta. &&\text{(squares)}
> \end{aligned}
> \tag{14}$$
>
> The bound uses [Equation 12](#eq-linearity-test-coefficient), and the last row uses [Equation 13](#eq-linearity-test-squares). Solve for the probability of failure.

> **NOTE:**
>
> **Example 7 (Spoiling a linear function bit by bit)** Start from a [linear function](#def-linear-bit-function) of six [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and flip its $64$ values one after another, in a random order, until $40$ are flipped. [Figure 3](#fig-linearity-test) shows each function on the way. Every point is on or above the line, as [Theorem 3](#thm-linearity-test) says. While few values are flipped, the test fails about three times as often as the bound says, because it reads three values.
>
> Show code
>
> ``` downlit
> ggplot2::ggplot(linearity_points, ggplot2::aes(distance, failure)) +
>   ggplot2::geom_abline(slope = 1, linetype = "dashed") +
>   ggplot2::geom_point() +
>   ggplot2::expand_limits(x = 0, y = 0) +
>   ggplot2::labs(
>     x = "share of values that differ from the nearest linear function",
>     y = "probability that the test fails"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Points that start at the origin and rise steeply, about three times as fast as the line below them. They bend toward the right and end in a cloud with failure probability near one half and distance near one third.](pcp-theorem_files/figure-html/fig-linearity-test-1.png)](pcp-theorem_files/figure-html/fig-linearity-test-1.png "Figure 3: Failure probability of the test against the distance to the nearest linear function. The line is the bound \delta.")
>
> Figure 3: Failure probability of the test against the distance to the nearest linear function. The line is the bound $\delta$.

> **NOTE:**
>
> **Proposition 3 (Two reads recover any value of a nearby linear function)** Let $f$ differ from the [linear function](#prp-linear-bit-functions) $x \mapsto u \cdot x$ on at most a share $\delta$ of ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, and let $Z$ be [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. For every $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, two reads of $f$ give the value at $x$ with high [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $${\Pr\mathopen{}\left(f(Z) \oplus f(Z \oplus x) = u \cdot x\right)\mathclose{}} \ge 1 - 2 \delta
> \tag{15}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Both $Z$ and $Z \oplus x$ are uniform on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. So each of the two reads differs from the [linear function](#prp-linear-bit-functions) with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $\delta$, and both agree with it with probability at least $1 - 2 \delta$. Then the two reads add up to $u \cdot Z \oplus u \cdot (Z \oplus x) = u \cdot x$.

> **NOTE:**
>
> **Example 8 (Repairing one wrong value)** Take the [linear function](#def-linear-bit-function) of $u = 101$ on three [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), and let $f$ have the wrong value at $x = 111$ only, so $\delta = 1/8$. Two reads at $Z$ and $Z \oplus 111$ recover the right value unless one of the two places is $111$ itself. Only $Z = 111$ and $Z = 000$ read that place. So the reads are right for $6$ of the $8$ choices of $Z$. The bound in [Proposition 3](#prp-self-correction) is the same share:
>
> $$1 - 2 \cdot\frac{1}{8} = \frac{6}{8}.
> \tag{16}$$

> **NOTE:**
>
> *Remark 3* (One read is not enough). A [verifier](#def-pcp-verifier) could read $f(x)$ itself, but it may be one of the wrong values. A dishonest proof can put its few mistakes exactly where the verifier needs to read. The two reads in [Proposition 3](#prp-self-correction) are each at a [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) place, so no choice of the wrong places helps. [Local decoding of the Hadamard code](https://morrison-lab.github.io/itds/error-correcting-codes.html#thm-hadamard-local-decoding) uses the same two reads for one letter of the message.

# 3 Long proofs that are fast to check

> **NOTE:**
>
> **Definition 4 (Quadratic equations over the bits)** An input of the [decision problem](p-and-np.llms.md#def-decision-problem) **QUADEQ** is a list of $m$ equations in $n$ unknown [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) $u_1, \dots, u_n$. Equation $k$ has given bits $a_{k, i j}$, for $i$ and $j$ from $1$ to $n$, and $b_k$:
>
> $$\bigoplus_{i, j} a_{k, i j} \, u_i u_j = b_k.
> \tag{17}$$
>
> The input is in QUADEQ if some $u \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ solves all $m$ equations. This definition is adapted from Arora and Barak ([2009, chap. 11](#ref-arora2009computational)).
>
> A single $u_i$ may occur too, because $u_i = u_i u_i$.

> **NOTE:**
>
> **Example 9 (Two equations in three unknown bits)** These two equations are an input of [QUADEQ](#def-quadratic-system) with $n = 3$ and $m = 2$:
>
> $$\begin{aligned}
> u_1 u_2 \oplus u_3 &= 1, \\
> u_1 u_3 \oplus u_2 &= 1.
> \end{aligned}
> \tag{18}$$
>
> The [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $u = 101$ solves both: $0 \oplus 1 = 1$ in the first, and $1 \oplus 0 = 1$ in the second. So the input is in QUADEQ.

> **NOTE:**
>
> **Theorem 4 (QUADEQ is NP-complete)** The problem [QUADEQ](#def-quadratic-system) is [NP-complete](reductions.llms.md#def-np-complete):
>
> $$\text{QUADEQ} \in \mathrm{NP}
> \quad \text{and} \quad
> \text{SAT} \le_p \text{QUADEQ}
> \tag{19}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. A solution $u$ is a [certificate](p-and-np.llms.md#def-class-np), so [QUADEQ](#def-quadratic-system) is in [NP](p-and-np.llms.md#def-class-np).
>
> [SAT](reductions.llms.md#def-sat) is [NP-complete](reductions.llms.md#def-np-complete) by the [Cook–Levin theorem](reductions.llms.md#thm-cook-levin). Let us [reduce](reductions.llms.md#def-reduction) it to QUADEQ. Give each variable of the [formula](reductions.llms.md#def-sat) an unknown [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit), and give each AND, OR and NOT in it an unknown bit $z$ for its value. If its inputs have the bits $x$ and $y$, or only $x$, add an equation:
>
> $$\begin{aligned}
> z \oplus x y &= 0 &&\text{for AND}, \\
> z \oplus x \oplus y \oplus x y &= 0 &&\text{for OR}, \\
> z \oplus x &= 1 &&\text{for NOT}.
> \end{aligned}
> \tag{20}$$
>
> Add one more equation: the bit of the whole formula is $1$. An assignment that makes the formula true gives a solution, and a solution gives such an assignment.

> **NOTE:**
>
> **Example 10 (A formula with three gates becomes four equations)** Take the [formula](reductions.llms.md#def-sat) $(x \lor y) \land \lnot y$. Let $z_1$ be the [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit) of $x \lor y$, let $z_2$ be the bit of $\lnot y$, and let $z_3$ be the bit of the whole formula. The [reduction](#thm-quadeq-np-complete) gives an input of [QUADEQ](#def-quadratic-system) with $5$ unknown bits and $4$ equations:
>
> $$\begin{aligned}
> z_1 \oplus x \oplus y \oplus x y &= 0, \\
> z_2 \oplus y &= 1, \\
> z_3 \oplus z_1 z_2 &= 0, \\
> z_3 &= 1.
> \end{aligned}
> \tag{21}$$
>
> The formula is true only for $x = 1$ and $y = 0$. Those values make $z_1$, $z_2$, and $z_3$ all equal to $1$, which is the only solution of the four equations.

> **NOTE:**
>
> **Example 11 (A solution written out as two long lists)** Take the solution $u = 101$ of the [two equations](#exm-quadratic-system). Let $u \otimes u$ be the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of the $n^2 = 9$ products $u_i u_j$:
>
> $$u \otimes u = 101 \; 000 \; 101.
> \tag{22}$$
>
> The proof for the [verifier](#def-pcp-verifier) below has two parts:
>
> - the $2^3 = 8$ values of the [linear function](#prp-linear-bit-functions) $x \mapsto u \cdot x$;
> - the $2^9 = 512$ values of the linear function $z \mapsto (u \otimes u) \cdot z$.
>
> [Figure 4](#fig-long-proof) shows all $520$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Each equation is a question about one bit of the second part. The first equation, for example, asks whether $(u \otimes u) \cdot z = 1$ for $z = 010 \; 000 \; 001$.
>
> Show code
>
> ``` downlit
> ggplot2::ggplot(proof_bits, ggplot2::aes(across, -down, fill = bit)) +
>   ggplot2::geom_tile(color = "gray70") +
>   ggplot2::scale_fill_manual(values = c("white", "black")) +
>   ggplot2::facet_wrap(
>     ggplot2::vars(part), ncol = 1, scales = "free_y", space = "free_y"
>   ) +
>   ggplot2::theme_void() +
>   ggplot2::theme(
>     legend.position = "bottom",
>     strip.text = ggplot2::element_text(
>       margin = ggplot2::margin(6, 0, 4, 0)
>     )
>   )
> ```
>
> [![Two blocks of small black and white squares. The first part is a single row of 8 squares, 4 of them black. The second part has 8 rows of 64 squares in a regular pattern that is half black.](pcp-theorem_files/figure-html/fig-long-proof-1.png)](pcp-theorem_files/figure-html/fig-long-proof-1.png "Figure 4: The proof that 101 solves the system. Each square is one bit, in the order of the inputs.")
>
> Figure 4: The proof that $101$ solves the system. Each square is one bit, in the order of the inputs.

> **NOTE:**
>
> **Theorem 5 (A long proof of any NP statement can be checked by reading 168 bits)** For every [decision problem](p-and-np.llms.md#def-decision-problem) $L$ in [NP](p-and-np.llms.md#def-class-np), some polynomial $r$ gives an $(r, 168)$-[verifier](#def-pcp-verifier) for $L$:
>
> $$L \in \mathrm{NP}
> \quad \text{implies} \quad
> L \text{ has an } (r, 168)\text{-verifier}
> \tag{23}$$
>
> (adapted from [Arora and Barak 2009, chap. 11](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. [QUADEQ](#def-quadratic-system) is [NP-complete](#thm-quadeq-np-complete), so $L$ [reduces to it](reductions.llms.md#def-reduction). A [verifier](#def-pcp-verifier) for $L$ can first compute the [reduction](reductions.llms.md#def-reduction), so it is enough to find a verifier for QUADEQ.
>
> **The proof.** It has two parts: a list of values of a function $f$ on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, and a list of values of a function $g$ on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{n^2}$. For a solution $u$, let $f(x) = u \cdot x$. Let $u \otimes u$ be the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of all products $u_i u_j$, and let $g(z) = (u \otimes u) \cdot z$.
>
> **One round.** All draws are [uniform](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) and [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt):
>
> 1.  *Are both parts linear?* Run the [three-read test](#thm-linearity-test) on $f$ and on $g$. This takes $6$ reads.
> 2.  *Does* $g$ hold the products? Draw $R$ and $R'$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. Read $f(R)$ and $f(R')$, and recover the value of $g$ at $R \otimes R'$ with [two reads](#prp-self-correction). Reject if $f(R) f(R')$ is not that value. This takes $4$ reads.
> 3.  *Are the equations true?* Draw a [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit) $S_k$ for each equation, and add up the equations with $S_k = 1$. Their sum is one equation, with coefficients $z_{ij}$ and right side $b$. Recover the value of $g$ at $z$ with two reads, and reject if it is not $b$.
>
> The round reads $6 + 4 + 2 = 12$ bits. It draws $4 n^2 + 4 n + m$ bits: $2 n + 2 n^2$ for check 1, $2 n + n^2$ for check 2, and $m + n^2$ for check 3. Both $n$ and $m$ are at most a polynomial in the length of the input of $L$, because the reduction [runs in polynomial time](p-and-np.llms.md#def-runs-in-time).
>
> **A true statement.** The proof made from a solution $u$ passes every check. For the second one,
>
> $$(u \otimes u) \cdot (R \otimes R') = (u \cdot R) (u \cdot R').
> \tag{24}$$
>
> **A false statement.** Suppose that no $u$ solves the system, and take any $f$ and $g$. Each round rejects with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1/20$, in one of three ways.
>
> - $f$ or $g$ differs from every [linear function](#def-linear-bit-function) on at least $1/20$ of its inputs. Then check 1 rejects with probability at least $1/20$, by [Theorem 3](#thm-linearity-test).
> - $f$ differs from $u \cdot x$ on less than $1/20$ of its inputs, and $g$ differs from $w \cdot z$ on less than $1/20$ of its inputs, for some $u$ and some $w$ other than $u \otimes u$. Let $D$ be the table of the bits $w_{ij} \oplus u_i u_j$. Some row of $D$ is not zero. Its dot product with $R'$ is $1$ [with probability](#prp-half-the-strings) $1/2$. Given that, the string of all rows’ dot products with $R'$ is not zero, so its dot product with $R$ is $1$ with probability $1/2$. Then $w \cdot (R \otimes R')$ differs from $(u \cdot R) (u \cdot R')$ with probability at least $1/4$. Each of the $4$ reads is wrong with probability at most $1/20$, so check 2 rejects with probability at least $1/4 - 4/20 = 1/20$.
> - $f$ differs from $u \cdot x$ on less than $1/20$ of its inputs, and $g$ differs from $(u \otimes u) \cdot z$ on less than $1/20$ of its inputs, for some $u$. Some equation is false for $u$. The random sum of equations is then false [with probability](#prp-half-the-strings) $1/2$. Each of the $2$ reads is wrong with probability at most $1/20$, so check 3 rejects with probability at least $1/2 - 2/20 = 2/5$.
>
> **Repeat.** Let the verifier run $14$ independent rounds. A false statement passes them all with a probability below one half:
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\text{all accept}\right)\mathclose{}} &\le \mathopen{}\left(\frac{19}{20}\right)\mathclose{}^{14} \\
> &\approx 0.49.
> \end{aligned}
> \tag{25}$$
>
> The verifier reads $14 \cdot 12 = 168$ bits.

> **NOTE:**
>
> **Example 12 (A dishonest proof that all unknown bits are zero)** The [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $u = 000$ solves neither of the [two equations](#exm-quadratic-system). Someone claims that it does, and sends a proof in which every [bit](https://morrison-lab.github.io/itds/entropy.html#def-bit) is $0$.
>
> - Checks 1 and 2 of the [verifier](#thm-np-long-proofs) always pass, because both parts are [linear](#def-linear-bit-function) and the second one holds the products.
> - Check 3 adds up a random choice of the two equations. The left side is always $0$. The right side is $1$ if exactly one equation is chosen, which has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$.
>
> So each round rejects with probability $1/2$, and the proof passes $14$ rounds with probability $2^{-14}$, less than one in ten thousand.

> **NOTE:**
>
> *Remark 4* (The proof is far longer than the statement). The proof has $2^n + 2^{n^2}$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). Already for $n = 10$ unknown bits, that is more than $10^{30}$. The [verifier](#def-pcp-verifier) never reads it all, because it needs only $n^2$ bits to name a position. [Theorem 2](#thm-pcp) is much stronger: its proofs have polynomial length. Its proof uses the verifier of [Theorem 5](#thm-np-long-proofs) on small pieces of the statement, where a proof of exponential length is still short. Arora and Barak ([2009, chap. 22](#ref-arora2009computational)) and Dinur ([2007](#ref-dinur2007pcp)) give the whole proof.

# 4 Exercises

> **NOTE:**
>
> **Exercise 1 (Repeating a check makes errors rare)** Let $L$ have an $(r, q)$-[verifier](#def-pcp-verifier), and let $k$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer).
>
> Find a verifier for $L$ that accepts every proof of an input outside $L$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $2^{-k}$, and count the [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) that it draws and reads.

> **NOTE:**
>
> *Solution 1*. Run the [verifier](#def-pcp-verifier) $k$ times on the same proof $\pi$, with [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) draws, and accept if every run accepts.
>
> - If $x \in L$, some proof is accepted by every run.
> - If $x \notin L$, each run accepts with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $1/2$, whatever $\pi$ is.
>
> The runs are independent, so in the second case the probabilities multiply:
>
> $${\Pr\mathopen{}\left(\text{every run accepts}\right)\mathclose{}} \le 2^{-k}.
> \tag{26}$$
>
> The repeated verifier draws at most $k \cdot r(n)$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads at most $k \cdot q(n)$ bits. Its [running time](randomized-computation.llms.md#def-probabilistic-running-time) is about $k$ times that of the given verifier.

> **NOTE:**
>
> **Corollary 1 (A constant number of reads makes the error as small as wanted)** Let $L$ be a problem in [NP](p-and-np.llms.md#def-class-np), and let $k$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). Then $L$ has a [verifier](#def-pcp-verifier) that draws ${O\mathopen{}\left(\log n\right)\mathclose{}}$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads a constant number of bits, and for an input $x$ outside $L$ it accepts each proof $\pi$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $2^{-k}$:
>
> $${\Pr\mathopen{}\left(V^{\pi}(x) = 1\right)\mathclose{}} \le 2^{-k}
> \quad \text{for every } \pi, \text{ if } x \notin L.
> \tag{27}$$

> **NOTE:**
>
> *Proof*. [Theorem 2](#thm-pcp) gives a [verifier](#def-pcp-verifier) for $L$ that draws ${O\mathopen{}\left(\log n\right)\mathclose{}}$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) and reads a constant number of bits. Run it $k$ times with [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) draws, and accept if every run accepts. The bound in [Equation 27](#eq-cor-repeat-verifier) is the solution to [Exercise 1](#exr-repeat-verifier). Since $k$ does not depend on $n$, $k$ times as many draws are still ${O\mathopen{}\left(\log n\right)\mathclose{}}$, and $k$ times as many reads are still a constant number.

> **NOTE:**
>
> **Example 13 (Ten rounds let a wrong formula pass less than once in a thousand times)** Let $V$ be the [verifier](#def-pcp-verifier) that [Theorem 2](#thm-pcp) gives for [SAT](reductions.llms.md#def-sat), and let $q$ be its number of reads. With $k = 10$ rounds, it reads $10 q$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). A [formula](reductions.llms.md#def-sat) that no values make true then passes with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most
>
> $$\begin{aligned}
> 2^{-10} &= \frac{1}{1024} \\
> &< 0.001.
> \end{aligned}
> \tag{28}$$
>
> The number $10 q$ is the same for every formula, however long the formula is.

> **NOTE:**
>
> **Exercise 2 (Testing the AND of two bits)** Let $f(x) = x_1$ AND $x_2$ for $x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^2$, as in [Example 5](#exm-linear-bit-function). Let $\delta$ be the smallest share of the four inputs on which $f$ differs from a [linear function](#def-linear-bit-function).
>
> Compare the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that $f$ fails the test in [Theorem 3](#thm-linearity-test) with $\delta$.

> **NOTE:**
>
> *Solution 2*. **The bound.** By [Table 1](#tbl-linear-bit-function), $f$ differs from the zero function at one of the four inputs, and from each other [linear function](#def-linear-bit-function) at one or three of them. So $\delta = 1/4$.
>
> **The test.** Expand the product:
>
> $$(x_1 \oplus y_1)(x_2 \oplus y_2)
> = x_1 x_2 \oplus x_1 y_2 \oplus y_1 x_2 \oplus y_1 y_2.
> \tag{29}$$
>
> The test compares this product with $x_1 x_2 \oplus y_1 y_2$. So it fails if the two middle products, $x_1 y_2$ and $y_1 x_2$, differ. They use different [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), so they are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), and each is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/4$. Hence
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\text{fails}\right)\mathclose{}} &= 2 \cdot\frac{1}{4} \cdot\frac{3}{4} \\
> &= \frac{3}{8}.
> \end{aligned}
> \tag{30}$$
>
> This probability is more than the bound $\delta = 1/4$.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, 11 and 22](#ref-arora2009computational)): the [PCP theorem](pcp-theorem.llms.md#thm-pcp), [a version with long proofs](pcp-theorem.llms.md#thm-np-long-proofs), and the full proof, which this page leaves out. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Arora, Sanjeev, Carsten Lund, Rajeev Motwani, Madhu Sudan, and Mario Szegedy. 1998. “Proof Verification and the Hardness of Approximation Problems.” *Journal of the ACM* 45 (3): 501–55. <https://doi.org/10.1145/278298.278306>.

Arora, Sanjeev, and Shmuel Safra. 1998. “Probabilistic Checking of Proofs: A New Characterization of NP.” *Journal of the ACM* 45 (1): 70–122. <https://doi.org/10.1145/273865.273901>.

Bellare, Mihir, Don Coppersmith, Johan Håstad, Marcos Kiwi, and Madhu Sudan. 1996. “Linearity Testing in Characteristic Two.” *IEEE Transactions on Information Theory* 42 (6): 1781–95. <https://doi.org/10.1109/18.556674>.

Blum, Manuel, Michael Luby, and Ronitt Rubinfeld. 1993. “Self-Testing/Correcting with Applications to Numerical Problems.” *Journal of Computer and System Sciences* 47 (3): 549–95. <https://doi.org/10.1016/0022-0000(93)90044-W>.

Dinur, Irit. 2007. “The PCP Theorem by Gap Amplification.” *Journal of the ACM* 54 (3): 12. <https://doi.org/10.1145/1236457.1236459>.

Wikipedia contributors. 2026. *Probabilistically Checkable Proof — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Probabilistically_checkable_proof>.

Back to top
