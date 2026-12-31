# Randomness extractors

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 06:00:18 (PST)

A [probabilistic algorithm](randomized-computation.llms.md#def-probabilistic-turing-machine) assumes fair and [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) coin flips, but physical sources of randomness are biased, and their [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) depend on each other. [Min-entropy](#def-weak-source) measures how much randomness such a source holds. [No fixed function](#thm-no-seedless-extractor) turns every weak source into even one fair bit. An [extractor](#def-extractor) succeeds with the help of a seed of uniform bits, and [hashing](#thm-leftover-hash) is one way to build it. When the seed is short, [a vote over all seeds](#thm-weak-source-majority) removes the need for uniform bits.

# 1 Sources that are not uniform

> **NOTE:**
>
> **Definition 1 (Weak random source)** Let $n$ be a positive integer, and let $k$ be a number in $[0, n]$. An $(n, k)$-source is a random [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $X$ in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ whose [min-entropy](https://morrison-lab.github.io/itds/min-entropy.html#def-min-entropy) is at least $k$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit):
>
> $${\Pr\mathopen{}\left(X = x\right)\mathclose{}} \le 2^{-k}
> \quad \text{for every } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \tag{1}$$
>
> (adapted from [Arora and Barak 2009, chap. 21](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 1 (Three sources on a hundred bits)**  
>
> - A [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{100}$ is a $(100, 100)$-[source](#def-weak-source).
> - Let $50$ of the [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) fair coin flips, and let each of the other bits copy one of them. Each possible string has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-50}$, so the string is a $(100, 50)$-source.
> - Let the bits be $100$ independent flips of a coin that shows $1$ with probability $3/4$. The most likely string is all ones, with probability $(3/4)^{100}$. So the string is a $(100, 41.5)$-source.
>
> [Figure 1](#fig-weak-source) compares the [min-entropy](https://morrison-lab.github.io/itds/min-entropy.html#def-min-entropy) of one flip with its [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).
>
> Show code
>
> ``` downlit
> flip_bits <- function(heads) {
>   parts <- ifelse(heads %in% c(0, 1), 0, heads * log2(heads))
>   rest <- 1 - heads
>   other <- ifelse(rest %in% c(0, 1), 0, rest * log2(rest))
>   -parts - other
> }
> flip_grid <- tidyr::expand_grid(
>   heads = seq(0, 1, by = 0.005),
>   measure = c("entropy", "min-entropy")
> )
> flip_values <- dplyr::mutate(
>   flip_grid,
>   size = ifelse(
>     measure == "entropy",
>     flip_bits(heads),
>     -log2(pmax(heads, 1 - heads))
>   )
> )
>
> ggplot2::ggplot(
>   flip_values,
>   ggplot2::aes(x = heads, y = size, color = measure, linetype = measure)
> ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::labs(
>     x = "probability of heads",
>     y = "bits in one flip",
>     color = NULL,
>     linetype = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two curves that rise from 0 to 1 bit at probability one half and fall back to 0. The curve for entropy is round, and the curve for min-entropy lies below it with a sharp peak.](extractors_files/figure-html/fig-weak-source-1.png)](extractors_files/figure-html/fig-weak-source-1.png "Figure 1: Entropy and min-entropy of one flip of a coin against its probability of heads. The min-entropy is never larger.")
>
> Figure 1: Entropy and min-entropy of one flip of a coin against its probability of heads. The min-entropy is never larger.

# 2 Fixed functions of a source

> **NOTE:**
>
> **Proposition 1 (Two flips of a biased coin that differ give a fair bit)** Let $B_1$ and $B_2$ be [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) flips of a coin that shows $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\rho$, a number in $(0, 1)$. If the two flips differ, then the first one is fair:
>
> $${{\Pr\mathopen{}\left(B_1 = 1 \mid B_1 \ne B_2\right)\mathclose{}}} = \frac{1}{2}
> \tag{2}$$
>
> (von Neumann’s trick, adapted from [Arora and Barak 2009, sec. 7.4](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. There are two ways for the flips to differ, and both have the same [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(B_1 = 1, B_2 = 0\right)\mathclose{}} &= \rho \mathopen{}\left(1 - \rho\right)\mathclose{} \\
> &= {\Pr\mathopen{}\left(B_1 = 0, B_2 = 1\right)\mathclose{}}.
> \end{aligned}
> \tag{3}$$
>
> So each way has [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) $1/2$ once we know that the flips differ.

> **NOTE:**
>
> **Example 2 (Fair bits from a coin that shows heads three times in four)** Flip the coin in pairs, write down the first flip of each pair that differs, and drop the other pairs. With $\rho = 3/4$, a pair differs with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2 \cdot(3/4) \cdot(1/4)$, which is $3/8$. So one fair bit takes $8/3$ pairs on average, or 5.3 flips. [Figure 2](#fig-von-neumann-coin) shows the average number of flips for other coins.
>
> Show code
>
> ``` downlit
> ggplot2::ggplot() +
>   ggplot2::geom_function(
>     fun = flips_needed,
>     xlim = c(0.05, 0.95),
>     linewidth = 1
>   ) +
>   ggplot2::expand_limits(y = 0) +
>   ggplot2::labs(x = "probability of heads", y = "flips per fair bit") +
>   ggplot2::theme_minimal()
> ```
>
> [![A curve shaped like a wide U against the probability of heads. Its lowest point is 4 flips at probability one half, and it rises to about 21 flips at probabilities 0.05 and 0.95.](extractors_files/figure-html/fig-von-neumann-coin-1.png)](extractors_files/figure-html/fig-von-neumann-coin-1.png "Figure 2: Average number of coin flips for each fair bit, when we keep the first flip of each pair that differs.")
>
> Figure 2: Average number of coin flips for each fair bit, when we keep the first flip of each pair that differs.

> **NOTE:**
>
> **Theorem 1 (No fixed function makes a fair bit from every weak source)** Let $n$ be a positive integer, and let $g$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$. Then some $(n, n - 1)$-[source](#def-weak-source) $X$ always gives the same output bit:
>
> $${\Pr\mathopen{}\left(g(X) = b\right)\mathclose{}} = 1
> \quad \text{for some } b \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}
> \tag{4}$$
>
> (adapted from [Arora and Barak 2009, chap. 21](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. There are $2^n$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, and $g$ gives each of them one of two values. So some value $b$ is given to at least $2^{n - 1}$ strings. Let $X$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from those strings. Then $g(X)$ always equals $b$, and each string has [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $2^{-(n - 1)}$. So $X$ is an $(n, n - 1)$-[source](#def-weak-source).

> **NOTE:**
>
> **Example 3 (A source that the exclusive or of all bits cannot use)** Let $g(x)$ be the [exclusive or](circuits.llms.md#exm-xor-circuit) of the three [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) of $x$. On a uniform [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), $g$ gives a fair bit. Let $X$ be uniform on the four strings with an [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) number of ones, the lower row of [Figure 3](#fig-no-seedless-extractor). Then $X$ is a $(3, 2)$-[source](#def-weak-source), and $g(X)$ is always $0$.
>
> Show code
>
> ``` downlit
> parity_boxes <- tibble::tibble(
>   string = c("000", "011", "101", "110", "001", "010", "100", "111"),
>   place = rep(1:4, times = 2),
>   parity = rep(c("0", "1"), each = 4)
> )
>
> ggplot2::ggplot(
>   parity_boxes,
>   ggplot2::aes(x = place, y = parity, fill = parity)
> ) +
>   ggplot2::geom_tile(color = "gray40", width = 0.9, height = 0.8) +
>   ggplot2::geom_text(ggplot2::aes(label = string)) +
>   ggplot2::scale_fill_manual(values = c("lightblue", "white")) +
>   ggplot2::labs(x = NULL, y = "exclusive or of the bits") +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(
>     legend.position = "none",
>     axis.text.x = ggplot2::element_blank(),
>     panel.grid = ggplot2::element_blank()
>   )
> ```
>
> [![Two rows of four boxes. The upper row, for exclusive or 1, holds 001, 010, 100 and 111. The lower row, for exclusive or 0, holds 000, 011, 101 and 110.](extractors_files/figure-html/fig-no-seedless-extractor-1.png)](extractors_files/figure-html/fig-no-seedless-extractor-1.png "Figure 3: The eight strings of three bits, sorted by the exclusive or of their bits. A source on one row makes the exclusive or constant.")
>
> Figure 3: The eight strings of three bits, sorted by the exclusive or of their bits. A source on one row makes the exclusive or constant.

# 3 Extractors with a seed

> **NOTE:**
>
> **Definition 2 (Randomness extractor)** Let $n$, $d$, and $m$ be positive integers, let $k$ be a number in $[0, n]$, and let $\varepsilon$ be a number in $[0, 1]$. Let $U_d$ and $U_m$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$ and ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$. A $(k, \varepsilon)$-extractor is a function $E$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$ whose output is within [statistical distance](https://morrison-lab.github.io/pds/divergences.html#def-tv-distance) $\varepsilon$ of a uniform [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), for every $(n, k)$-[source](#def-weak-source) $X$ that is [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $U_d$:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left(E(X, U_d), U_m\right)\mathclose{}} \le \varepsilon
> \tag{5}$$
>
> (adapted from [Arora and Barak 2009, chap. 21](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 4 (One bit from two bits, with a seed of two bits)** For $x = x_1 x_2$ and the seed $s = s_1 s_2$, let
>
> $$E(x, s) = (x_1 \land s_1) \oplus (x_2 \land s_2),
> \tag{6}$$
>
> where $\oplus$ is the [exclusive or](circuits.llms.md#exm-xor-circuit). The output is $0$ for every seed if $x$ is $00$. For the other three [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $x$, it is $1$ for exactly two of the four seeds.
>
> Let $X$ be a $(2, 1)$-[source](#def-weak-source). It is $00$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $1/2$, so $E(X, U_2)$ is $1$ with probability at least $1/4$ and at most $1/2$. Its [statistical distance](https://morrison-lab.github.io/pds/divergences.html#def-tv-distance) from a fair bit is then at most $1/4$, so $E$ is a $(1, 1/4)$-[extractor](#def-extractor). [Figure 4](#fig-extractor) shows the sources that are uniform on two strings.
>
> Show code
>
> ``` downlit
> pair_sources <- tibble::tibble(
>   source = c(
>     "00 or 01", "00 or 10", "00 or 11",
>     "01 or 10", "01 or 11", "10 or 11"
>   ),
>   one = c(1, 1, 1, 2, 2, 2) / 4
> )
>
> ggplot2::ggplot(pair_sources, ggplot2::aes(x = one, y = source)) +
>   ggplot2::geom_vline(xintercept = 1 / 2, linetype = "dotted") +
>   ggplot2::geom_point(size = 3) +
>   ggplot2::expand_limits(x = 0) +
>   ggplot2::labs(
>     x = "probability of output 1",
>     y = "source is uniform on"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Six points. The three sources that can give the string 00 are at 0.25, and the other three are on the dotted line at 0.5.](extractors_files/figure-html/fig-extractor-1.png)](extractors_files/figure-html/fig-extractor-1.png "Figure 4: Probability that the output bit is 1, for each source that is uniform on two strings of two bits. The dotted line is a fair bit.")
>
> Figure 4: Probability that the output bit is $1$, for each source that is uniform on two strings of two bits. The dotted line is a fair bit.

# 4 Extracting by hashing

> **NOTE:**
>
> **Definition 3 (Universal hash family)**  
>
> Let $n$, $d$, and $m$ be positive integers, and let $S$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$. A **universal hash family** is a list of functions $h_s$ from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$, one for each $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$, in which any two different [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $x$ and $y$ in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ rarely get the same value:
>
> $${\Pr\mathopen{}\left(h_S(x) = h_S(y)\right)\mathclose{}} \le 2^{-m}
> \tag{7}$$
>
> (adapted from [Cormen et al. 2009, sec. 11.3.3](#ref-cormen2009introduction)).

> **NOTE:**
>
> **Proposition 2 (Products with a random matrix of bits form a universal hash family)** Let $n$ and $m$ be positive integers. For each $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^{mn}$, let $s_{ij}$ be the bit of $s$ at position $(i - 1) n + j$, and let bit $i$ of $h_s(x)$ be
>
> $$(s_{i1} \land x_1) \oplus \cdots \oplus (s_{in} \land x_n)
> \quad \text{for } i = 1, \dots, m.
> \tag{8}$$
>
> These functions form a [universal hash family](#def-universal-hash).

> **NOTE:**
>
> *Proof*. Let $S$ be uniform on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{mn}$, and let $x$ and $y$ be different [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string). Pick a position $j$ at which they differ. Fix all the [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) of $S$ except $S_{1j}, \dots, S_{mj}$.
>
> Bit $i$ of $h_S(x)$ equals bit $i$ of $h_S(y)$ for only one of the two values of $S_{ij}$, because a change of $S_{ij}$ flips exactly one of the two bits. So the two bits agree with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$. The bits $S_{1j}, \dots, S_{mj}$ are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), so $h_S(x)$ and $h_S(y)$ agree in all $m$ bits with probability $2^{-m}$.

> **NOTE:**
>
> **Example 5 (Hashing three bits to two bits)** Take $n = 3$, $m = 2$, and the seed $s = 101011$, which holds the rows $101$ and $011$. For $x = 110$, [Equation 8](#eq-matrix-hash) gives
>
> - first bit: $(1 \land 1) \oplus (0 \land 1) \oplus (1 \land 0) = 1$
> - second bit: $(0 \land 1) \oplus (1 \land 1) \oplus (1 \land 0) = 1$
>
> So $h_s(110) = 11$. Of the $64$ seeds, 16 give the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $110$ and $011$ the same value, which is the share $2^{-2}$ that a [universal hash family](#def-universal-hash) allows.

> **NOTE:**
>
> **Theorem 2 (A universal hash family turns a weak source into nearly uniform bits)**  
>
> Let $h_s$ for $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$ be a [universal hash family](#def-universal-hash) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$, and let $X$ be an $(n, k)$-[source](#def-weak-source). Let $S$ be uniform on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$ and [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) of $X$, and let $U_{d + m}$ be uniform on ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{d + m}$. Then the seed followed by the hash value is close to uniform in [statistical distance](https://morrison-lab.github.io/pds/divergences.html#def-tv-distance), if $m$ is well below $k$:
>
> $${{d_{\mathrm{TV}}}\mathopen{}\left((S, h_S(X)), U_{d + m}\right)\mathclose{}} \le \frac{1}{2} \sqrt{2^{m - k}}
> \tag{9}$$
>
> (the leftover hash lemma, [Impagliazzo et al. 1989](#ref-impagliazzo1989pseudo); adapted from [Arora and Barak 2009, chap. 21](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. **Collisions.** Let $W = (S, h_S(X))$, and let $W' = (S', h_{S'}(X'))$ be an [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) copy of $W$. The two seeds agree with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $2^{-d}$. Given equal seeds, the two hash values agree in one of two cases:
>
> - The two source [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) are equal.
> - The two source strings differ, but they get the same hash value, which has probability at most $2^{-m}$ by [Equation 7](#eq-universal-hash).
>
> Add the probabilities of the two cases:
>
> $${\Pr\mathopen{}\left(W = W'\right)\mathclose{}} \le 2^{-d} \mathopen{}\left({\Pr\mathopen{}\left(X = X'\right)\mathclose{}} + 2^{-m}\right)\mathclose{}.
> \tag{10}$$
>
> The [collision probability](https://morrison-lab.github.io/itds/entropy.html#def-collision-probability) of $X$ is small, by [Equation 1](#eq-weak-source):
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(X = X'\right)\mathclose{}} &= \sum_{x} {\mathopen{}\left({\Pr\mathopen{}\left(X = x\right)\mathclose{}}\right)\mathclose{}}^{2} && \text{(copies)} \\
> &\le 2^{-k} \sum_{x} {\Pr\mathopen{}\left(X = x\right)\mathclose{}} && \text{(source)} \\
> &= 2^{-k}. && \text{(sum to 1)}
> \end{aligned}
> \tag{11}$$
>
> **Squared differences.** Let $N = 2^{d + m}$ be the number of values that $W$ can take. Expand the [square](https://morrison-lab.github.io/mds/algebra-basics.html#def-square), and use that the probabilities ${\Pr\mathopen{}\left(W = w\right)\mathclose{}}$ sum to $1$:
>
> $$\begin{aligned}
> \sum_{w} {\mathopen{}\left({\Pr\mathopen{}\left(W = w\right)\mathclose{}} - \frac{1}{N}\right)\mathclose{}}^{2}
> &= {\Pr\mathopen{}\left(W = W'\right)\mathclose{}} - \frac{1}{N} \\
> &\le 2^{-d - k}.
> \end{aligned}
> \tag{12}$$
>
> The last step uses [Equation 10](#eq-leftover-collision) and [Equation 11](#eq-leftover-source-collision), whose terms $2^{-d - m}$ and $1/N$ are equal.
>
> **Absolute differences.** The [statistical distance](https://morrison-lab.github.io/pds/divergences.html#thm-tv-distance-half-sum) is half the sum of the absolute differences. The [Cauchy-Schwarz inequality](https://morrison-lab.github.io/lads/linear-algebra-inner-products.html#thm-cauchy-schwarz) bounds that sum over $N$ terms:
>
> $$\begin{aligned}
> {{d_{\mathrm{TV}}}\mathopen{}\left(W, U_{d + m}\right)\mathclose{}}
> &= \frac{1}{2} \sum_{w} \mathopen{}\left|{\Pr\mathopen{}\left(W = w\right)\mathclose{}} - \frac{1}{N}\right|\mathclose{} && \text{(half sum)} \\
> &\le \frac{1}{2} \sqrt{N \sum_{w} {\mathopen{}\left({\Pr\mathopen{}\left(W = w\right)\mathclose{}} - \frac{1}{N}\right)\mathclose{}}^{2}} && \text{(Cauchy-Schwarz)} \\
> &\le \frac{1}{2} \sqrt{2^{d + m} \cdot 2^{-d - k}}. && \text{(insert)}
> \end{aligned}
> \tag{13}$$
>
> The last line equals the right side of [Equation 9](#eq-leftover-hash).

> **NOTE:**
>
> **Corollary 1 (A hash value slightly shorter than the min-entropy is nearly uniform)** Let $h_s$ for $s \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$ be a [universal hash family](#def-universal-hash) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$, let $k$ be a number in $[0, n]$, and let $\varepsilon$ be a number in $(0, 1/2]$. Then $E(x, s) = (s, h_s(x))$, whose output has $d + m$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit), is a $(k, \varepsilon)$-[extractor](#def-extractor) if the hash values are short enough:
>
> $$m \le k - 2 \log_2 \frac{1}{2 \varepsilon}.
> \tag{14}$$

> **NOTE:**
>
> *Proof*. [Equation 14](#eq-hash-extractor) says that $2^{m - k}$ is at most $(2 \varepsilon)^2$. The right side of [Equation 9](#eq-leftover-hash) is then at most $\varepsilon$, so [Theorem 2](#thm-leftover-hash) gives [Equation 5](#eq-extractor), with $d + m$ as the output length.

> **NOTE:**
>
> **Example 6 (Nearly uniform bits from a string of a thousand bits)** Let $X$ be a $(1000, 300)$-[source](#def-weak-source), and let $\varepsilon= 10^{-6}$. [Corollary 1](#cor-hash-extractor) allows hash values of 262 [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). The other 38 bits of [min-entropy](https://morrison-lab.github.io/itds/min-entropy.html#def-min-entropy) are lost, and [Figure 5](#fig-hash-extractor) shows that this loss does not grow with $k$. With the [matrix family](#prp-matrix-hash), the seed has $1000 \cdot 262$ bits, far more than the hash value. The seed is not used up, though: it is part of the output, which is close to uniform as a whole.
>
> Show code
>
> ``` downlit
> length_grid <- tidyr::expand_grid(
>   entropy = 80:400,
>   distance = c(1e-2, 1e-6, 1e-12)
> )
> length_values <- dplyr::mutate(
>   length_grid,
>   output = hash_length(entropy, distance),
>   distance = factor(distance, levels = c(1e-2, 1e-6, 1e-12))
> )
>
> ggplot2::ggplot(
>   length_values,
>   ggplot2::aes(
>     x = entropy,
>     y = output,
>     color = distance,
>     linetype = distance
>   )
> ) +
>   ggplot2::geom_abline(linetype = "dotted") +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::labs(
>     x = "min-entropy of the source, k",
>     y = "length of the hash value, m",
>     color = "statistical distance",
>     linetype = "statistical distance"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Three parallel lines below the dotted line, each rising by one bit for each bit of min-entropy. The line for distance 0.01 is 12 bits below the dotted line, the line for 1e-06 about 38 bits below, and the line for 1e-12 about 78 bits below.](extractors_files/figure-html/fig-hash-extractor-1.png)](extractors_files/figure-html/fig-hash-extractor-1.png "Figure 5: Longest hash value that the corollary allows against the min-entropy k of the source, for three statistical distances \varepsilon. The dotted line is m = k.")
>
> Figure 5: Longest hash value that the corollary allows against the min-entropy $k$ of the source, for three statistical distances $\varepsilon$. The dotted line is $m = k$.

# 5 Running an algorithm on a weak source

> **NOTE:**
>
> **Theorem 3 (The majority over all seeds is rarely wrong on a weak source)** Let $M$ be a [probabilistic Turing machine](randomized-computation.llms.md#def-probabilistic-turing-machine) that [decides a problem](randomized-computation.llms.md#def-bounded-error) $L$ with error at most $1/4$, let $z$ be an input, and let $m$ be the length of the [coin strings](randomized-computation.llms.md#def-coin-string) for $z$. Let $E$ be a $(k, \varepsilon)$-[extractor](#def-extractor) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$, for a number $\varepsilon$ in $[0, 1/4)$, and let $X$ be an $(n, k')$-[source](#def-weak-source), for a number $k'$ in $[k, n]$. Then the majority of the $2^d$ answers $M(z; E(X, s))$, one for each seed $s$, is wrong with small [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability):
>
> $${\Pr\mathopen{}\left(\text{at least half of the answers are wrong}\right)\mathclose{}} < 2^{k - k'}
> \tag{15}$$
>
> (adapted from [Arora and Barak 2009, chap. 21](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Call a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $x$ in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ *bad* if at least half of the answers $M(z; E(x, s))$ are wrong. We show that fewer than $2^k$ strings are bad.
>
> Suppose instead that at least $2^k$ strings are bad, and let $Y$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from the bad strings. Then $Y$ is an $(n, k)$-[source](#def-weak-source). Let $D$ be the set of [coin strings](randomized-computation.llms.md#def-coin-string) on which $M$ gives the wrong answer for $z$. For each bad string, a seed chosen uniformly gives a wrong answer with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at least $1/2$:
>
> $${\Pr\mathopen{}\left(E(Y, U_d) \in D\right)\mathclose{}} \ge \frac{1}{2}.
> \tag{16}$$
>
> But a uniform coin string is in $D$ with probability at most $1/4$. By [Equation 5](#eq-extractor), the output of $E$ lies in $D$ with probability at most $1/4 + \varepsilon$, which is less than $1/2$. This contradicts [Equation 16](#eq-weak-source-bad).
>
> So fewer than $2^k$ strings are bad. By [Equation 1](#eq-weak-source), $X$ takes each of them with probability at most $2^{-k'}$, so $X$ is bad with probability less than $2^k \cdot 2^{-k'}$.

> **NOTE:**
>
> **Example 7 (A little more min-entropy makes an error very rare)** Suppose that $E$ is a $(300, 1/8)$-[extractor](#def-extractor) for [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $1000$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). On a $(1000, 400)$-[source](#def-weak-source), [Theorem 3](#thm-weak-source-majority) bounds the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of a wrong majority by $2^{300 - 400}$, which is $2^{-100}$. The machine $M$ alone may be wrong one time in four.

> **NOTE:**
>
> *Remark 1* (The vote needs an extractor with a short seed). The vote in [Theorem 3](#thm-weak-source-majority) runs $M$ once for each of the $2^d$ seeds, so it takes [polynomial time](p-and-np.llms.md#def-class-p) only if $d$ is ${O\mathopen{}\left(\log n\right)\mathclose{}}$. The seed of the [matrix family](#prp-matrix-hash) is far longer. [Extractors](#def-extractor) with seeds of ${O\mathopen{}\left(\log n\right)\mathclose{}}$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit) do exist, and Trevisan’s is built from an [error-correcting code](https://morrison-lab.github.io/itds/error-correcting-codes.html#def-block-code) and a [pseudorandom generator](pseudorandom-generators.llms.md#def-pseudorandom-generator) ([Arora and Barak 2009, chap. 21](#ref-arora2009computational)).

# 6 Exercises

> **NOTE:**
>
> **Exercise 1 (An extractor cannot create randomness)** Let $k$ be one of the integers from $1$ to $n$, and let $E$ be a $(k, \varepsilon)$-[extractor](#def-extractor) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n \times {\mathopen{}\left\{0, 1\right\}\mathclose{}}^d$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^m$, for a number $\varepsilon$ in $[0, 1)$.
>
> Show that $m \le k + d + \log_2 \frac{1}{1 - \varepsilon}$.

> **NOTE:**
>
> *Solution 1*. Let $X$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from a set of $2^k$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string), which is an $(n, k)$-[source](#def-weak-source). With $2^d$ seeds, $E(X, U_d)$ takes at most $2^{k + d}$ values. Let $T$ be the set of those values. Then $E(X, U_d)$ is always in $T$, and $U_m$ is in $T$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) at most $2^{k + d - m}$.
>
> The two probabilities differ by at most the [statistical distance](https://morrison-lab.github.io/pds/divergences.html#def-tv-distance), so
>
> $$1 - 2^{k + d - m} \le \varepsilon.
> \tag{17}$$
>
> Move $\varepsilon$ to the left and the power to the right, and take logarithms:
>
> $$\log_2 (1 - \varepsilon) \le k + d - m.
> \tag{18}$$
>
> Solving for $m$ gives the bound.

> **NOTE:**
>
> **Exercise 2 (Counting the flips of a biased coin that an extractor needs)** A coin shows $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $3/4$, and its flips are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).
>
> Find the smallest number of flips that form a [source](#def-weak-source) with [min-entropy](https://morrison-lab.github.io/itds/min-entropy.html#def-min-entropy) at least $300$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit).

> **NOTE:**
>
> *Solution 2*. The most likely [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ flips is all ones, with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $(3/4)^n$. So the [min-entropy](https://morrison-lab.github.io/itds/min-entropy.html#def-min-entropy) is $n \log_2 (4/3)$ [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). It is at least $300$ if
>
> $$n \ge \frac{300}{\log_2 (4/3)} \approx 722.83,
> \tag{19}$$
>
> so the smallest number of flips is 723.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, chap. 21](#ref-arora2009computational)): [weak random sources](extractors.llms.md#def-weak-source), [extractors](extractors.llms.md#def-extractor), and expanders, which this page leaves out. A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Cormen, Thomas H., Charles E. Leiserson, Ronald L. Rivest, and Clifford Stein. 2009. *Introduction to Algorithms*. 3rd ed. MIT Press.

Impagliazzo, Russell, Leonid A. Levin, and Michael Luby. 1989. “Pseudo-Random Generation from One-Way Functions.” *Proceedings of the Twenty-First Annual ACM Symposium on Theory of Computing*, 12–24. <https://doi.org/10.1145/73007.73009>.

Back to top
