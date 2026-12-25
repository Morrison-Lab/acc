# Streaming algorithms

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 12:38:45 (PST)

Some data sets are too large to store, and others arrive one item at a time and are never stored. A [one-pass streaming algorithm](#def-streaming-algorithm) reads such data once and keeps only a small summary in memory. Some statistics, such as the sample mean, need very little memory in that setting. Others, such as the exact [number of distinct items](#def-distinct-count), need [one bit for every item that could occur](#thm-exact-distinct). An algorithm that uses random numbers and gives an approximate answer can estimate them with far less.

# 1 Reading the data once

> **NOTE:**
>
> **Definition 1 (Stream)** Let $\Omega$ be a finite set, whose elements are called *items*. A **stream** of length $n$ is a finite sequence of $n$ items:
>
> $$(a_1, \dots, a_n) \in \Omega^n.
> \tag{1}$$
>
> The same item may occur more than once, and a stream may be empty, with $n = 0$ (adapted from [Alon et al. 1999](#ref-alon1999space)).

> **NOTE:**
>
> **Example 1 (Two streams of the same five items)** Let $\Omega= {\mathopen{}\left\{1, \dots, 10\right\}\mathclose{}}$. The sequence $7, 3, 7, 7, 5$ is a [stream](#def-stream) of length $n = 5$, in which the item $7$ occurs three times. The sequence $3, 5, 7, 7, 7$ has the same items in a different order, so it is a different stream.

> **NOTE:**
>
> **Definition 2 (One-pass streaming algorithm)** A **one-pass streaming algorithm** with $s$ bits of memory, for [streams](#def-stream) of items from a finite set $\Omega$, has three parts:
>
> - a start state $q_0 \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^s$;
> - an *update function* $g$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^s \times \Omega$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^s$;
> - an *output function* $r$, defined on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^s$.
>
> If the memory that an algorithm needs grows with the length of the stream, fix a largest length, and let $s$ depend on it.
>
> The algorithm reads the items $a_1, \dots, a_n$ in order. Its memory $q_t$ after item $t$ depends only on its memory before that item and on the item:
>
> $$q_t = g(q_{t - 1}, a_t), \quad t = 1, \dots, n.
> \tag{2}$$
>
> Its output is $r(q_n)$. A *randomized* streaming algorithm chooses $q_0$ at random before it reads the stream, and a *deterministic* one has a fixed $q_0$ (adapted from [Alon et al. 1999](#ref-alon1999space)).

> **NOTE:**
>
> **Example 2 (The sample mean and variance need three numbers)** A data set named `diamonds` in the R package ggplot2 records the prices of 53,940 diamonds, in whole dollars. Read as a [stream](#def-stream) $a_1, \dots, a_n$, the prices have a sample mean $\bar{a}$ and a sample variance $s_a^2$ that depend on the stream only through its length, its sum, and its sum of squares:
>
> $$\bar{a} = \frac{1}{n} \sum_{t = 1}^{n} a_t,
> \qquad
> s_a^2 = \frac{1}{n - 1} \mathopen{}\left(\sum_{t = 1}^{n} a_t^2 - n \bar{a}^2\right)\mathclose{}.
> \tag{3}$$
>
> So a [one-pass streaming algorithm](#def-streaming-algorithm) can keep those three integers and nothing else.
>
> The code keeps the three integers in `memory` and updates them once per price. The last lines compare the result with [`mean()`](https://rdrr.io/r/base/mean.html) and [`var()`](https://rdrr.io/r/stats/cor.html), which use the whole data set.
>
> Show code
>
> ``` downlit
> prices <- as.numeric(ggplot2::diamonds$price)
> memory <- c(n = 0, sum = 0, sum_sq = 0)
> for (a in prices) {
>   memory <- memory + c(1, a, a^2)
> }
> n <- memory[["n"]]
> one_pass_mean <- memory[["sum"]] / n
> one_pass_var <- (memory[["sum_sq"]] - n * one_pass_mean^2) / (n - 1)
> tibble::tibble(
>   statistic = c("mean", "variance"),
>   one_pass = c(one_pass_mean, one_pass_var),
>   all_data = c(mean(prices), var(prices))
> )
> ```
>
> At the end, the three integers take 85 bits in binary, while a list of all the prices takes 809,100, at 15 bits each.

> **NOTE:**
>
> *Remark 1* (The model counts memory and nothing else). A [streaming algorithm](#def-streaming-algorithm) cannot go back to an earlier item, so its memory must hold everything it will need later. A [Turing machine](models-of-computation.llms.md#def-turing-machine) can go back: the machine in [the palindrome example](models-of-computation.llms.md#exm-palindrome-machine) moves its input head back to the start and reads the input again.
>
> The model puts no limit on the time or the scratch memory that computing $g$ and $r$ takes. So a lower bound on $s$ for deterministic streaming algorithms holds for every deterministic program that reads the data once, however long it computes. An algorithm is practical only when $g$ and $r$ are also cheap to compute, as they are in the algorithms on this page.

# 2 Counting distinct items exactly

> **NOTE:**
>
> **Definition 3 (Number of distinct items)** The **number of distinct items** in a [stream](#def-stream) $a_1, \dots, a_n$ is the [cardinality](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-cardinality) of the set of items that occur in it:
>
> $$D(a_1, \dots, a_n) \stackrel{\text{def}}{=}{\mathopen{}\left|{\mathopen{}\left\{a_1, \dots, a_n\right\}\mathclose{}}\right|\mathclose{}}.
> \tag{4}$$
>
> An empty stream has $D = 0$ ([Alon et al. 1999](#ref-alon1999space) call this number $F_0$).

> **NOTE:**
>
> **Example 3 (A stream of five items with three distinct ones)** In the [stream](#def-stream) $7, 3, 7, 7, 5$, the items that occur are $3$, $5$, and $7$. So the [number of distinct items](#def-distinct-count) is
>
> $$D(7, 3, 7, 7, 5) = {\mathopen{}\left|{\mathopen{}\left\{3, 5, 7\right\}\mathclose{}}\right|\mathclose{}} = 3.
> \tag{5}$$
>
> If $3$ arrives next, the number stays $3$. If $4$ arrives next, it becomes $4$. An algorithm must be able to tell these two cases apart, so its memory must record in some way which items have already occurred.

> **NOTE:**
>
> **Theorem 1 (Exact counting needs one bit for each possible item)** A deterministic [one-pass streaming algorithm](#def-streaming-algorithm) that outputs the [number of distinct items](#def-distinct-count) of every [stream](#def-stream) of items from $\Omega$ has at least one bit of memory for each element of $\Omega$:
>
> $$s \ge {\mathopen{}\left|\Omega\right|\mathclose{}}.
> \tag{6}$$
>
> Some such algorithm has exactly ${\mathopen{}\left|\Omega\right|\mathclose{}}$ bits. Proposition 3.7 of Alon et al. ([1999](#ref-alon1999space)) gives a lower bound of the same order that also covers estimates within 10%.

> **NOTE:**
>
> *Proof*. *Lower bound.* For each set $A \subseteq \Omega$, let $q(A) \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^s$ be the algorithm’s memory after it reads the elements of $A$, once each, in some fixed order.
>
> Suppose that $s < {\mathopen{}\left|\Omega\right|\mathclose{}}$. There are $2^{{\mathopen{}\left|\Omega\right|\mathclose{}}}$ sets $A$ and only $2^s$ memory states, so by the [pigeonhole principle](https://morrison-lab.github.io/mcs/chapters/counting.html#thm-pigeonhole) two different sets $A$ and $B$ have $q(A) = q(B)$. The algorithm gives the same output after both, so $A$ and $B$ have the same number of elements. They are different sets, so some item $z$ is in $A$ but not in $B$.
>
> Now let $z$ arrive next. The memory was the same after both [streams](#def-stream), so by [Equation 2](#eq-stream-update) it is the same after $z$ too, and so is the output. But the correct outputs differ:
>
> $${\mathopen{}\left|A \cup {\mathopen{}\left\{z\right\}\mathclose{}}\right|\mathclose{}} = {\mathopen{}\left|A\right|\mathclose{}}
> \quad \text{and} \quad
> {\mathopen{}\left|B \cup {\mathopen{}\left\{z\right\}\mathclose{}}\right|\mathclose{}} = {\mathopen{}\left|B\right|\mathclose{}} + 1 = {\mathopen{}\left|A\right|\mathclose{}} + 1.
> \tag{7}$$
>
> So the algorithm is wrong on at least one of the two streams, a contradiction. The argument uses only streams of length at most ${\mathopen{}\left|\Omega\right|\mathclose{}} + 1$.
>
> *Upper bound.* Keep one bit for each element of $\Omega$, starting at $0$. When an item arrives, set its bit to $1$. At the end, output the number of bits that are $1$.

> **NOTE:**
>
> **Example 4 (Counting the different visitors to a website)** An IPv4 internet address has 32 binary digits, so there are ${\mathopen{}\left|\Omega\right|\mathclose{}} = 2^{32}$ possible addresses. The addresses that visit a website form a [stream](#def-stream). By [Theorem 1](#thm-exact-distinct), a deterministic [one-pass streaming algorithm](#def-streaming-algorithm) that counts the different addresses exactly in every such stream needs at least $2^{32}$ bits:
>
> $$\frac{2^{32} \text{ bits}}{8 \text{ bits per byte}}
> = 2^{29} \text{ bytes}
> \approx 537 \text{ megabytes}.
> \tag{8}$$
>
> A table with one bit for each address uses exactly that much.

> **NOTE:**
>
> *Remark 2* (Saving memory takes both randomness and approximation). [Theorem 1](#thm-exact-distinct) rules out a small exact deterministic algorithm. Giving up only one of the two properties does not help much. Alon et al. ([1999](#ref-alon1999space)) proved two lower bounds on the memory $s$ of a [one-pass streaming algorithm](#def-streaming-algorithm) for the [number of distinct items](#def-distinct-count), both proportional to ${\mathopen{}\left|\Omega\right|\mathclose{}}$:
>
> - one for every deterministic algorithm whose output is always within 10% of the correct number (their proposition 3.7);
> - one for every randomized algorithm whose output is exactly right with probability at least a fixed number greater than $1/2$ (their proposition 3.8).
>
> An algorithm that is random and also approximate can use far less memory, as [Theorem 2](#thm-kmv) shows later on this page.

# 3 Estimating the number of distinct items

> **NOTE:**
>
> **Definition 4 (Random line hash function)** Let $p$ be a [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime). A **random line hash function** modulo $p$ is the random function
>
> $$h(x) \stackrel{\text{def}}{=}(\alpha x + \beta) \bmod p,
> \quad x \in {\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}},
> \tag{9}$$
>
> where $\alpha$ is uniform on ${\mathopen{}\left\{1, \dots, p - 1\right\}\mathclose{}}$, $\beta$ is uniform on ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$, and the two are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) (adapted from [Cormen et al. 2009, sec. 11.3.3](#ref-cormen2009introduction)).

> **NOTE:**
>
> **Example 5 (One random line modulo 11)** Let $p = 11$, and suppose that the random choices are $\alpha = 3$ and $\beta = 4$. Then the [hash function](#def-random-line-hash) is $h(x) = (3 x + 4) \bmod 11$, so $h(7) = 25 \bmod 11 = 3$ and $h(3) = 13 \bmod 11 = 2$.

> **NOTE:**
>
> **Lemma 1 (A random line modulo a prime is equally likely to give each pair of different values)** Let $h$ be a [random line hash function](#def-random-line-hash) modulo a [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) $p$. For two different integers $x$ and $y$ in ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$, the pair $(h(x), h(y))$ is uniformly distributed on the $p (p - 1)$ ordered pairs of different elements of ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$:
>
> $${\Pr\mathopen{}\left(h(x) = u, h(y) = v\right)\mathclose{}} = \frac{1}{p (p - 1)}
> \quad \text{whenever } u \ne v
> \tag{10}$$
>
> (adapted from [Cormen et al. 2009, sec. 11.3.3](#ref-cormen2009introduction)).

> **NOTE:**
>
> *Proof*. Fix $x \ne y$ and $u \ne v$ in ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$. The pair $(\alpha, \beta)$ gives $h(x) = u$ and $h(y) = v$ exactly when
>
> $$\alpha x + \beta \equiv u
> \quad \text{and} \quad
> \alpha y + \beta \equiv v
> \pmod p.
> \tag{11}$$
>
> Subtracting the two [congruences](https://morrison-lab.github.io/mcs/chapters/divisibility.html#def-congruence) gives $\alpha (x - y) \equiv u - v$. Since $p$ is prime and $x - y$ is not a multiple of $p$, $x - y$ has an [inverse modulo](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-modular-inverse) $p$. So there is exactly one solution for $\alpha$ in ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$, and it is not $0$ because $u \ne v$. Then $\beta \equiv u - \alpha x$ has exactly one solution too. So exactly one of the $p (p - 1)$ equally likely pairs $(\alpha, \beta)$ gives $h(x) = u$ and $h(y) = v$.

> **NOTE:**
>
> **Example 6 (All the random lines modulo 5)** Let $p = 5$, and take the two integers $x = 0$ and $y = 1$. [Table 1](#tbl-random-line-hash) lists $(h(0), h(1)) = (\beta, (\alpha + \beta) \bmod 5)$ for each of the $4 \cdot 5 = 20$ equally likely choices of $\alpha$ and $\beta$.
>
> |              | $\beta = 0$ | $\beta = 1$ | $\beta = 2$ | $\beta = 3$ | $\beta = 4$ |
> |:-------------|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
> | $\alpha = 1$ |  $(0, 1)$   |  $(1, 2)$   |  $(2, 3)$   |  $(3, 4)$   |  $(4, 0)$   |
> | $\alpha = 2$ |  $(0, 2)$   |  $(1, 3)$   |  $(2, 4)$   |  $(3, 0)$   |  $(4, 1)$   |
> | $\alpha = 3$ |  $(0, 3)$   |  $(1, 4)$   |  $(2, 0)$   |  $(3, 1)$   |  $(4, 2)$   |
> | $\alpha = 4$ |  $(0, 4)$   |  $(1, 0)$   |  $(2, 1)$   |  $(3, 2)$   |  $(4, 3)$   |
>
> Table 1: The pair $(h(0), h(1))$ for every choice of $\alpha$ and $\beta$ when $p = 5$.
>
> Each of the 20 ordered pairs of different numbers from $0$ to $4$ occurs exactly once, as [Lemma 1](#lem-random-line-hash) says.

> **NOTE:**
>
> **Definition 5 (The k-minimum-values sketch)** Let the items be integers in ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$ for a [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) $p$, and let $k$ be a positive integer. The **k-minimum-values sketch** is the randomized [streaming algorithm](#def-streaming-algorithm) that chooses a [random line hash function](#def-random-line-hash) $h$ modulo $p$ before the [stream](#def-stream) starts, and then keeps the $k$ smallest different values among $h(a_1), h(a_2), \dots$, or all of them while there are fewer than $k$.
>
> Let $W$ be the largest value it holds at the end. Its output is the estimate
>
> $$\hat{D} \stackrel{\text{def}}{=}
> \begin{cases}
> \dfrac{k p}{W + 1} &\text{if it holds } k \text{ values}, \\[1ex]
> \text{the number of values it holds} &\text{if it holds fewer than } k
> \end{cases}
> \tag{12}$$
>
> (adapted from [Bar-Yossef et al. 2002](#ref-baryossef2002counting)).

> **NOTE:**
>
> **Example 7 (The sketch of a stream of five items)** Let $p = 11$, and suppose that the random choice gives $h(x) = (3 x + 4) \bmod 11$. On the [stream](#def-stream) $7, 3, 7, 7, 5$, the [k-minimum-values sketch](#def-kmv) with $k = 2$ holds the values in [Table 2](#tbl-kmv-small).
>
> | item | hash value | values held after the item |
> |:----:|:----------:|:---------------------------|
> |  7   |     3      | 3                          |
> |  3   |     2      | 2, 3                       |
> |  7   |     3      | 2, 3                       |
> |  7   |     3      | 2, 3                       |
> |  5   |     8      | 2, 3                       |
>
> Table 2: The k-minimum-values sketch with $k = 2$ after each item of a stream.
>
> At the end $W = 3$, so the estimate is $\hat{D} = 2 \cdot 11 / (3 + 1) = 5.5$. The [number of distinct items](#def-distinct-count) is $3$. With $k = 4$, the [sketch](#def-kmv) would hold all three hash values, and its output would be exactly $3$.

> **NOTE:**
>
> *Remark 3* (The k-th smallest of many random values is small). A repeated item has the same hash value each time, so it does not change what the [sketch](#def-kmv) holds. By [Lemma 1](#lem-random-line-hash), different items have different hash values, and each item’s hash value is uniformly distributed on ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$. If $D$ such values were spread evenly over that range, the $k$-th smallest would be near $k p / D$. Solving $W + 1 = k p / D$ for $D$ gives the estimate in [Equation 12](#eq-kmv).

> **NOTE:**
>
> **Theorem 2 (The k-minimum-values estimate is probably close to the number of distinct items)** Let $D$ be the [number of distinct items](#def-distinct-count) in a [stream](#def-stream), let $\hat{D}$ be the output of the [k-minimum-values sketch](#def-kmv), and let $\varepsilon$ be a number between $0$ and $1$. Over the random choice of the [hash function](#def-random-line-hash), for a fixed stream, the probability that the relative error is more than $\varepsilon$ is at most $2 / (k \varepsilon^2)$:
>
> $${\Pr\mathopen{}\left(\mathopen{}\left|\hat{D} - D\right|\mathclose{} > \varepsilon D\right)\mathclose{}} \le \frac{2}{k \varepsilon^2}.
> \tag{13}$$
>
> The [sketch](#def-kmv) uses ${O\mathopen{}\left(k \log_2 p\right)\mathclose{}}$ bits of memory, in [big-O notation](https://morrison-lab.github.io/mcs/chapters/asymptotic-notation.html#def-big-o) (adapted from [Bar-Yossef et al. 2002](#ref-baryossef2002counting)).

> **NOTE:**
>
> *Proof*. *Memory.* Each of the $k$ values, and each of $\alpha$ and $\beta$, is an integer below $p$, which takes ${\mathopen{}\left\lceil\log_2 p\right\rceil\mathclose{}}$ bits. The number of values held is at most $k$, and takes ${\mathopen{}\left\lceil\log_2 (k + 1)\right\rceil\mathclose{}}$ bits. Since ${\mathopen{}\left\lceil\log_2 (k + 1)\right\rceil\mathclose{}} \le k$, the total is ${O\mathopen{}\left(k \log_2 p\right)\mathclose{}}$.
>
> *Error.* Different items have different hash values, by [Lemma 1](#lem-random-line-hash). So with fewer than $k$ [distinct items](#def-distinct-count), the [sketch](#def-kmv) holds one value for each of them, and the estimate is exact. Now let there be at least $k$ distinct items, $D \ge k$. Then $W$ is the $k$-th smallest of their $D$ hash values. For an integer $\tau$ from $1$ to $p$, let $N_\tau$ count the distinct items $x$ in the [stream](#def-stream) with $h(x) < \tau$. Each hash value is uniformly distributed on ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$, so by [linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation)
>
> $${\mathbb{E}\mathopen{}\left[N_\tau\right]\mathclose{}} = \frac{D \tau}{p}.
> \tag{14}$$
>
> For two distinct items $x$ and $y$, [Lemma 1](#lem-random-line-hash) gives
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(h(x) < \tau, h(y) < \tau\right)\mathclose{}}
> &= \frac{\tau (\tau - 1)}{p (p - 1)} \\
> &\le \frac{\tau^2}{p^2} &&\text{since } \tau \le p \\
> &= {\Pr\mathopen{}\left(h(x) < \tau\right)\mathclose{}} \, {\Pr\mathopen{}\left(h(y) < \tau\right)\mathclose{}}.
> \end{aligned}
> \tag{15}$$
>
> So the indicators of $h(x) < \tau$ and $h(y) < \tau$ have a [covariance](https://morrison-lab.github.io/pds/variance-covariance.html#def-cov) of at most $0$. The [variance](https://morrison-lab.github.io/pds/variance-covariance.html#def-variance) of $N_\tau$, a sum of $D$ such indicators, is then at most the sum of their variances. An indicator with mean $\tau / p$ has variance $(\tau / p)(1 - \tau / p) \le \tau / p$, so
>
> $${\operatorname{Var}\mathopen{}\left(N_\tau\right)\mathclose{}} \le \frac{D \tau}{p} = {\mathbb{E}\mathopen{}\left[N_\tau\right]\mathclose{}}.
> \tag{16}$$
>
> The sketch’s largest value $W$ is less than $\tau$ exactly when at least $k$ hash values are:
>
> $$W < \tau \quad \text{if and only if} \quad N_\tau \ge k.
> \tag{17}$$
>
> *The estimate is too large.* Let $\tau$ be the largest integer below $k p / ((1 + \varepsilon) D)$. Then $\hat{D} > (1 + \varepsilon) D$ means that $W + 1 < k p / ((1 + \varepsilon) D)$, which means that $W + 1 \le \tau$, or $W < \tau$. If $\tau = 0$, that is impossible. Otherwise $\tau$ is from $1$ to $p$, since $D \ge k$, and $N_\tau \ge k$ by [Equation 17](#eq-kmv-threshold). The mean of $N_\tau$ is less than $k / (1 + \varepsilon)$, by [Equation 14](#eq-kmv-count-mean). So $N_\tau$ exceeds its mean by more than
>
> $$k - \frac{k}{1 + \varepsilon} = \frac{k \varepsilon}{1 + \varepsilon}.
> \tag{18}$$
>
> By [Chebyshev’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-chebyshev) and [Equation 16](#eq-kmv-count-variance),
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\hat{D} > (1 + \varepsilon) D\right)\mathclose{}}
> &\le {\operatorname{Var}\mathopen{}\left(N_\tau\right)\mathclose{}} \cdot \mathopen{}\left(\frac{1 + \varepsilon}{k \varepsilon}\right)\mathclose{}^2 \\
> &\le \frac{k}{1 + \varepsilon} \cdot \frac{(1 + \varepsilon)^2}{k^2 \varepsilon^2} \\
> &= \frac{1 + \varepsilon}{k \varepsilon^2}.
> \end{aligned}
> \tag{19}$$
>
> *The estimate is too small.* Let $b = k p / ((1 - \varepsilon) D)$, and let $\tau = \mathopen{}\left\lfloor b\right\rfloor\mathclose{}$. Then $\hat{D} < (1 - \varepsilon) D$ means that $W + 1 > b$. Since $W + 1$ is an integer, that means $W + 1 > \tau$, or $W \ge \tau$. If $\tau \ge p$, that is impossible, because $W \le p - 1$. Otherwise $\tau$ is from $1$ to $p - 1$, since $b$ is more than $k p / D$, which is at least $k$. By [Equation 17](#eq-kmv-threshold), $N_\tau$ is an integer less than $k$, so it is at most $k - 1$. Since $\tau > b - 1$ and $D \le p$,
>
> $${\mathbb{E}\mathopen{}\left[N_\tau\right]\mathclose{}}
> = \frac{D \tau}{p}
> > \frac{D b}{p} - \frac{D}{p}
> \ge \frac{k}{1 - \varepsilon} - 1.
> \tag{20}$$
>
> So $N_\tau$ is below its mean by more than
>
> $$\mathopen{}\left(\frac{k}{1 - \varepsilon} - 1\right)\mathclose{} - (k - 1) = \frac{k \varepsilon}{1 - \varepsilon}.
> \tag{21}$$
>
> Since $\tau \le b$, the variance of $N_\tau$ is at most $D b / p$, which is $k / (1 - \varepsilon)$. By Chebyshev’s inequality,
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(\hat{D} < (1 - \varepsilon) D\right)\mathclose{}}
> &\le \frac{k}{1 - \varepsilon} \cdot \frac{(1 - \varepsilon)^2}{k^2 \varepsilon^2} \\
> &= \frac{1 - \varepsilon}{k \varepsilon^2}.
> \end{aligned}
> \tag{22}$$
>
> Adding [Equation 19](#eq-kmv-too-large) and [Equation 22](#eq-kmv-too-small) gives $2 / (k \varepsilon^2)$.

> **NOTE:**
>
> **Example 8 (Counting the distinct prices of 53,940 diamonds)** This example counts the different prices in the [diamonds data](#exm-one-pass-moments).
>
> Show code
>
> ``` downlit
> prices <- ggplot2::diamonds$price
> distinct_prices <- unique(prices)
> true_count <- length(distinct_prices)
> p <- 32749 # the largest prime below 2^15
> ```
>
> The prices are integers from 326 to 18,823, and 11,602 of them are different. Take $p = 32{,}749$, the largest [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) below $2^{15}$, so that every price is less than $p$ and a value takes 15 bits. Counting the distinct prices exactly with one bit for each integer below $p$ takes 32,749 bits, as in the proof of [Theorem 1](#thm-exact-distinct). The [k-minimum-values sketch](#def-kmv) with $k = 400$ holds 400 values of 15 bits each, two more numbers of 15 bits for $\alpha$ and $\beta$, and a 9-bit count, which is 6,039 bits.
>
> The error bound in [Theorem 2](#thm-kmv) depends on $k$ and not on the number of items. Setting its bound $2 / (k \varepsilon^2)$ to $1/3$ gives $\varepsilon^2 = 6 / k$, so the relative error is at most $\sqrt{6 / k}$ with probability at least $2/3$. For $k = 400$, the limit is about 0.12.
>
> Show code
>
> ``` downlit
> kmv_estimate <- function(k, items = distinct_prices) {
>   alpha <- sample(p - 1, 1)
>   beta <- sample(p, 1) - 1
>   hashes <- (alpha * items + beta) %% p
>   k * p / (sort(hashes, partial = k)[k] + 1)
> }
>
> set.seed(201)
> sketch_sizes <- rep(c(50, 100, 200, 400), each = 300)
> error <- vapply(sketch_sizes, kmv_estimate, numeric(1)) / true_count - 1
> errors <- tibble::tibble(k = sketch_sizes, error = error)
> limit <- function(k) sqrt(6 / k)
> ggplot2::ggplot(errors, ggplot2::aes(x = k, y = error)) +
>   ggplot2::geom_function(fun = limit, linetype = 2) +
>   ggplot2::geom_function(fun = function(k) -limit(k), linetype = 2) +
>   ggplot2::geom_jitter(width = 0.04, height = 0, alpha = 0.2) +
>   ggplot2::scale_x_log10(breaks = unique(sketch_sizes)) +
>   ggplot2::labs(x = "number of values kept, k", y = "relative error") +
>   ggplot2::theme_minimal()
> ```
>
> [![Four columns of points at k = 50, 100, 200 and 400, centered near zero. They shorten from about plus or minus 0.2 at k = 50 to 0.08 at k = 400. Two dashed curves approach zero from above and below. A few points are above them, with errors as large as 1.5.](streaming_files/figure-html/fig-kmv-error-1.png)](streaming_files/figure-html/fig-kmv-error-1.png "Figure 1: Relative error (\hat{D} - D) / D of the k-minimum-values estimate of the number of distinct diamond prices, for 300 random hash functions at each of four values of k. The two dashed curves are at \pm \sqrt{6 / k}. By Theorem 2, each estimate has an error between them with probability at least 2/3.")
>
> Figure 1: Relative error $(\hat{D} - D) / D$ of the k-minimum-values estimate of the number of distinct diamond prices, for 300 random hash functions at each of four values of $k$. The two dashed curves are at $\pm \sqrt{6 / k}$. By [Theorem 2](#thm-kmv), each estimate has an error between them with probability at least $2/3$.
>
> In [Figure 1](#fig-kmv-error), 99% of the estimates are between the curves, well above the guaranteed two thirds. A few estimates are far too large. [Lemma 1](#lem-random-line-hash) controls only pairs of items, so for some choices of $\alpha$ many prices have small hash values together. [Theorem 2](#thm-kmv) allows for such choices, and says that they are rare.

# 4 Estimating how often each item occurs

> **NOTE:**
>
> **Definition 6 (The Count-Min sketch)** Let the items be integers in ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$ for a [prime](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-prime) $p$, and let $w$ and $d$ be positive integers. The **Count-Min sketch** is the randomized [streaming algorithm](#def-streaming-algorithm) that keeps a table of counters $C_{i, j}$ with $d$ rows and $w$ columns, all starting at $0$. Before the [stream](#def-stream) starts, it chooses $d$ [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [random line hash functions](#def-random-line-hash) $h_1, \dots, h_d$ modulo $p$. When an item $a$ arrives, it adds $1$ to one counter in each row $i$, the one in column $h_i(a) \bmod w$.
>
> Its estimate of the number of times that item $x$ occurred is the smallest of the $d$ counters for $x$:
>
> $$\hat{f}(x) \stackrel{\text{def}}{=}\min_{i \in {\mathopen{}\left\{1, \dots, d\right\}\mathclose{}}} C_{i, \, h_i(x) \bmod w}
> \tag{23}$$
>
> (adapted from [Cormode and Muthukrishnan 2005](#ref-cormode2005improved)).

> **NOTE:**
>
> **Example 9 (A table with two rows and two columns)** Let $p = 11$ and $d = w = 2$, and suppose that the random choices give $h_1(x) = (3 x + 4) \bmod 11$ and $h_2(x) = (2 x + 1) \bmod 11$. On the [stream](#def-stream) $7, 3, 7, 7, 5$, the [Count-Min sketch](#def-count-min) ends with the counters in [Table 3](#tbl-count-min-small).
>
> |       |     column 0      |  column 1  |
> |:------|:-----------------:|:----------:|
> | row 1 | 2 (items 3 and 5) | 3 (item 7) |
> | row 2 | 4 (items 7 and 5) | 1 (item 3) |
>
> Table 3: The counters of a Count-Min sketch, with the items that each one counts.
>
> The estimates are the smaller counter for each item:
>
> $$\begin{aligned}
> \hat{f}(7) &= \min {\mathopen{}\left\{3, 4\right\}\mathclose{}} = 3, \\
> \hat{f}(3) &= \min {\mathopen{}\left\{2, 1\right\}\mathclose{}} = 1, \\
> \hat{f}(5) &= \min {\mathopen{}\left\{2, 4\right\}\mathclose{}} = 2.
> \end{aligned}
> \tag{24}$$
>
> The first two are correct. The third is too large by $1$, because item $5$ shares a counter with another item in both rows.

> **NOTE:**
>
> **Theorem 3 (Count-Min estimates are never too small and rarely much too large)** Let $f(x)$ be the number of times that item $x$ occurs in a [stream](#def-stream) of $n$ items, and let $\hat{f}(x)$ be its [Count-Min](#def-count-min) estimate. For a fixed stream and a fixed item, the estimate is never less than $f(x)$, and it exceeds $f(x)$ by more than $2 n / w$ with probability at most $2^{-d}$ over the random choice of the [hash functions](#def-random-line-hash):
>
> $$\hat{f}(x) \ge f(x)
> \quad \text{and} \quad
> {\Pr\mathopen{}\left(\hat{f}(x) > f(x) + \frac{2 n}{w}\right)\mathclose{}} \le 2^{-d}.
> \tag{25}$$
>
> The [sketch](#def-count-min) keeps $d w$ counters, each an integer from $0$ to $n$, and $2 d$ integers below $p$ (adapted from [Cormode and Muthukrishnan 2005](#ref-cormode2005improved)).

> **NOTE:**
>
> *Proof*. Fix $x$ and a row $i$. Let $Z_i$ be the counter for $x$ in row $i$ minus $f(x)$. Every occurrence of $x$ adds $1$ to that counter, so $Z_i$ is the number of occurrences of other items that share the counter:
>
> $$Z_i = \sum_{y \ne x} f(y) \, {\mathbb{1}\mathopen{}\left(h_i(y) \bmod w = h_i(x) \bmod w\right)\mathclose{}} \ge 0.
> \tag{26}$$
>
> So every counter for $x$ is at least $f(x)$, and so is the smallest of them.
>
> For $y \ne x$, [Lemma 1](#lem-random-line-hash) says that, given $h_i(x) = u$, the value $h_i(y)$ is uniformly distributed on the $p - 1$ other elements of ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$. At most ${\mathopen{}\left\lceil p / w\right\rceil\mathclose{}}$ elements of ${\mathopen{}\left\{0, \dots, p - 1\right\}\mathclose{}}$ have the same remainder modulo $w$ as $u$, and one of them is $u$ itself. Since ${\mathopen{}\left\lceil p / w\right\rceil\mathclose{}} \le (p + w - 1) / w$,
>
> $${\Pr\mathopen{}\left(h_i(y) \bmod w = h_i(x) \bmod w\right)\mathclose{}}
> \le \frac{{\mathopen{}\left\lceil p / w\right\rceil\mathclose{}} - 1}{p - 1}
> \le \frac{(p - 1) / w}{p - 1}
> = \frac{1}{w}.
> \tag{27}$$
>
> By [linearity of expectation](https://morrison-lab.github.io/pds/expectation.html#thm-linearity-expectation), the mean of the excess is at most
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[Z_i\right]\mathclose{}}
> &\le \frac{1}{w} \sum_{y \ne x} f(y) &&\text{since each term has mean at most } f(y) / w \\
> &\le \frac{n}{w} &&\text{since the counts } f(y) \text{ add up to at most } n.
> \end{aligned}
> \tag{28}$$
>
> If $n = 0$, every counter is $0$ and the estimate is exact. Otherwise [Markov’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-markov) gives
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(Z_i > \frac{2 n}{w}\right)\mathclose{}}
> &\le \frac{{\mathbb{E}\mathopen{}\left[Z_i\right]\mathclose{}}}{2 n / w} \\
> &\le \frac{n / w}{2 n / w} &&\text{since } {\mathbb{E}\mathopen{}\left[Z_i\right]\mathclose{}} \le n / w \\
> &= \frac{1}{2}.
> \end{aligned}
> \tag{29}$$
>
> The estimate exceeds $f(x)$ by more than $2 n / w$ only when $Z_i > 2 n / w$ in all $d$ rows. The rows use [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) [hash functions](#def-random-line-hash), so that has probability at most $(1/2)^d = 2^{-d}$.

> **NOTE:**
>
> **Example 10 (Finding the most common diamond prices)** This example estimates how often each price occurs in the [diamonds data](#exm-one-pass-moments).
>
> Show code
>
> ``` downlit
> prices <- ggplot2::diamonds$price
> n_items <- length(prices)
> p <- 32749 # the largest prime below 2^15
> n_rows <- 4
> n_cols <- 2000
> price_counts <- tibble::tibble(price = prices) |>
>   dplyr::count(price, name = "true_count")
> ```
>
> The [stream](#def-stream) of 53,940 prices has 11,602 different prices. A [Count-Min sketch](#def-count-min) with $d = 4$ rows and $w = 2{,}000$ columns keeps 8,000 counters, fewer than one for each different price. By [Theorem 3](#thm-count-min), each estimate is more than $2 n / w \approx 54$ too large with probability at most $2^{-4} = 1/16$.
>
> Show code
>
> ``` downlit
> set.seed(201)
> row_estimates <- replicate(n_rows, {
>   alpha <- sample(p - 1, 1)
>   beta <- sample(p, 1) - 1
>   column <- function(x) ((alpha * x + beta) %% p) %% n_cols + 1
>   counters <- tabulate(column(prices), n_cols)
>   counters[column(price_counts$price)]
> })
> price_counts$estimate <- apply(row_estimates, 1, min)
>
> ggplot2::ggplot(price_counts, ggplot2::aes(true_count, estimate)) +
>   ggplot2::geom_point(alpha = 0.2, size = 0.8) +
>   ggplot2::geom_abline(slope = 1, intercept = 0) +
>   ggplot2::geom_abline(
>     slope = 1, intercept = 2 * n_items / n_cols, linetype = "dashed"
>   ) +
>   ggplot2::labs(x = "true count", y = "Count-Min estimate") +
>   ggplot2::theme_minimal()
> ```
>
> [![Scatter plot of estimated count against true count, from 0 to about 150. Every point is on or above a solid diagonal line and below a dashed line parallel to it, 54 higher. Most points have true counts below 25.](streaming_files/figure-html/fig-count-min-1.png)](streaming_files/figure-html/fig-count-min-1.png "Figure 2: Count-Min estimate against the true count, for each different price in the diamonds data. No point is below the solid line, where the estimate equals the true count. The dashed line is 2 n / w above it, and each estimate is above it with probability at most 1/16.")
>
> Figure 2: Count-Min estimate against the true count, for each different price in the diamonds data. No point is below the solid line, where the estimate equals the true count. The dashed line is $2 n / w$ above it, and each estimate is above it with probability at most $1/16$.
>
> In [Figure 2](#fig-count-min), the largest excess is 52, and the median excess is 11. The most common price, \$605, occurs 132 times, and its estimate is 144. Such an error is small compared with the count of a common price. It is large compared with the count of a price that occurs once or twice, so the [sketch](#def-count-min) is useful for finding common items and not for counting rare ones.

> **NOTE:**
>
> *Remark 4* (The two sketches in practice). The memory in [Theorem 2](#thm-kmv) and [Theorem 3](#thm-count-min) depends on the accuracy asked for. It depends only through logarithms on the number of possible items and the length of the [stream](#def-stream). So the saving over exact counting grows with the data. HyperLogLog, a later algorithm for the [number of distinct items](#def-distinct-count), estimates counts beyond $10^9$ with a typical accuracy of 2% in 1.5 kilobytes of memory ([Flajolet et al. 2007](#ref-flajolet2007hyperloglog)).

# 5 Exercises

> **NOTE:**
>
> **Exercise 1 (Detecting a repeated item)** Show that a deterministic [one-pass streaming algorithm](#def-streaming-algorithm) that outputs $1$ if some item occurs more than once in the [stream](#def-stream), and $0$ otherwise, has at least ${\mathopen{}\left|\Omega\right|\mathclose{}}$ bits of memory.

> **NOTE:**
>
> *Solution 1*. Suppose that the algorithm has $s < {\mathopen{}\left|\Omega\right|\mathclose{}}$ bits. For each set $A \subseteq \Omega$, let the algorithm read the elements of $A$, once each. There are $2^{{\mathopen{}\left|\Omega\right|\mathclose{}}}$ sets and only $2^s$ memory states, so by the [pigeonhole principle](https://morrison-lab.github.io/mcs/chapters/counting.html#thm-pigeonhole) two different sets $A$ and $B$ lead to the same memory state. Some item $z$ is in one of them and not in the other. Name the sets so that $z \in A$ and $z \notin B$.
>
> Let $z$ arrive next. The memory was the same after both [streams](#def-stream), so the output is now the same too. But $z$ occurs twice in the first stream, where the correct output is $1$, and no item repeats in the second, where the correct output is $0$. So the algorithm is wrong on one of them, a contradiction.

> **NOTE:**
>
> **Exercise 2 (Finding a majority item with one item and one counter)** A [one-pass streaming algorithm](#def-streaming-algorithm) keeps one item $c$, the *candidate*, and one counter $m$, which starts at $0$. When an item $a$ arrives:
>
> - if $m = 0$, set $c$ to $a$ and $m$ to $1$;
> - if $m > 0$ and $a = c$, add $1$ to $m$;
> - if $m > 0$ and $a \ne c$, subtract $1$ from $m$.
>
> Show that if some item $v$ occurs more than $n / 2$ times in a [stream](#def-stream) of $n$ items, then $c = v$ at the end.

> **NOTE:**
>
> *Solution 2*. Boyer and Moore ([1991](#ref-boyer1991mjrty)) published this algorithm under the name MJRTY. After each item, let
>
> $$z =
> \begin{cases}
> m &\text{if } c = v, \\
> -m &\text{if } c \ne v,
> \end{cases}
> \tag{30}$$
>
> with $z = 0$ before the first item. Follow $z$ as an item $a$ arrives.
>
> If $a = v$, then $z$ goes up by $1$ in every case:
>
> - if $m = 0$, then $c$ becomes $v$ and $z$ goes from $0$ to $1$;
> - if $m > 0$ and $c = v$, then $m$ goes up by $1$, and so does $z = m$;
> - if $m > 0$ and $c \ne v$, then $m$ goes down by $1$, so $z = -m$ goes up by $1$.
>
> If $a \ne v$, then $z$ goes down by at most $1$ in every case:
>
> - if $m = 0$, then $c$ becomes $a$ and $z$ goes from $0$ to $-1$;
> - if $m > 0$ and $c = v$, then $m$ goes down by $1$, and so does $z = m$;
> - if $m > 0$ and $c = a$, then $m$ goes up by $1$, so $z = -m$ goes down by $1$;
> - if $m > 0$, $c \ne v$, and $c \ne a$, then $m$ goes down by $1$, so $z = -m$ goes up by $1$.
>
> Let $f(v)$ be the number of times that $v$ occurs. The other $n - f(v)$ items lower $z$ by at most $1$ each, so at the end
>
> $$z \ge f(v) - (n - f(v)) = 2 f(v) - n > 0.
> \tag{31}$$
>
> A positive $z$ means that $c = v$.
>
> The condition matters. On the [stream](#def-stream) $1, 1, 2, 2, 3$, no item is in the majority, and the algorithm ends with $c = 3$. A second pass that counts the occurrences of $c$ tells the two cases apart.

# Further reading

> **NOTE:**
>
> - Cormen et al. ([2009, sec. 11.3.3](#ref-cormen2009introduction)): universal hashing, the source of [the random line hash function](streaming.llms.md#def-random-line-hash).
> - Alon et al. ([1999](#ref-alon1999space)): estimating the [number of distinct items](streaming.llms.md#def-distinct-count) and other statistics of a [stream](streaming.llms.md#def-stream), and lower bounds on the memory they need.

# References

Alon, Noga, Yossi Matias, and Mario Szegedy. 1999. “The Space Complexity of Approximating the Frequency Moments.” *Journal of Computer and System Sciences* 58 (1): 137–47. <https://doi.org/10.1006/jcss.1997.1545>.

Bar-Yossef, Ziv, T. S. Jayram, Ravi Kumar, D. Sivakumar, and Luca Trevisan. 2002. “Counting Distinct Elements in a Data Stream.” *Randomization and Approximation Techniques in Computer Science*, 1–10. <https://doi.org/10.1007/3-540-45726-7_1>.

Boyer, Robert S., and J Strother Moore. 1991. “MJRTY—a Fast Majority Vote Algorithm.” In *Automated Reasoning*. Springer Netherlands. <https://doi.org/10.1007/978-94-011-3488-0_5>.

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Cormode, Graham, and S. Muthukrishnan. 2005. “An Improved Data Stream Summary: The Count-Min Sketch and Its Applications.” *Journal of Algorithms* 55 (1): 58–75. <https://doi.org/10.1016/j.jalgor.2003.12.001>.

Flajolet, Philippe, Éric Fusy, Olivier Gandouet, and Frédéric Meunier. 2007. “HyperLogLog: The Analysis of a Near-Optimal Cardinality Estimation Algorithm.” *Discrete Mathematics & Theoretical Computer Science* DMTCS Proceedings vol. AH. <https://doi.org/10.46298/dmtcs.3545>.

Back to top
