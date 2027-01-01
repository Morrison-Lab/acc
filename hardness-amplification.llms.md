# Hardness amplification

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-31 18:27:41 (PST)

A [pseudorandom generator](pseudorandom-generators.llms.md#def-pseudorandom-generator) needs a function that small [circuits](circuits.llms.md#def-boolean-circuit) compute hardly better than a coin toss does. An argument that a function is hard may say much less: that every small circuit [is wrong on some of its inputs](#def-hard-on-share), and maybe on only a few. Hardness amplification turns the weaker property into the stronger one. The main tool is the [exclusive or of many copies](#def-xor-power) of the function. [Yao’s XOR lemma](#thm-yao-xor) shows that it works, and the proof finds [a part of the inputs](#lem-hardcore) on which the original function already looks like a coin toss.

# 1 Functions that are hard on part of their inputs

> **NOTE:**
>
> **Definition 1 (Hard on a share of the inputs)** Let $n$ and $S$ be positive integers, let $\delta$ be a number in $[0, 1]$, let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, and let $U_n$ be chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. The function $f$ is $\delta$-hard for size $S$ if
>
> $${\Pr\mathopen{}\left(C(U_n) \ne f(U_n)\right)\mathclose{}} \ge \delta
> \tag{1}$$
>
> for every [Boolean circuit](circuits.llms.md#def-boolean-circuit) $C$ with $n$ inputs and [size](circuits.llms.md#def-circuit-size) at most $S$ (adapted from [Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 1 (Exclusive or is hard on a quarter of its inputs, for small circuits)** Let $f(x_1, x_2)$ be the [exclusive or](circuits.llms.md#exm-xor-circuit) of two bits. The [pseudorandom generators page](pseudorandom-generators.llms.md#exm-xor-hardness) finds the best [circuits](circuits.llms.md#def-boolean-circuit) of each [size](circuits.llms.md#def-circuit-size):
>
> - The best circuits of size $2$ are wrong on half of the inputs.
> - The best circuits of sizes $3$, $4$, and $5$ are wrong on a quarter of the inputs.
> - Some circuit of size $6$ is never wrong.
>
> So $f$ is $1/2$-hard for size $2$ and $1/4$-hard for size $5$. It is not $\delta$-hard for size $6$ for any positive $\delta$. [Figure 1](#fig-xor-hard-on-share) shows the three levels.
>
> Show code
>
> ``` downlit
> fewest_wrong <- tibble::tibble(
>   size = 2:8,
>   wrong = c(1 / 2, 1 / 4, 1 / 4, 1 / 4, 0, 0, 0)
> )
>
> ggplot2::ggplot(fewest_wrong, ggplot2::aes(x = size, y = wrong)) +
>   ggplot2::geom_point(size = 3) +
>   ggplot2::labs(
>     x = "largest circuit size allowed, S",
>     y = "smallest share of wrong answers"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Points against the largest size allowed, from 2 to 8. The height is one half at size 2, one quarter at sizes 3, 4 and 5, and zero from size 6 on.](hardness-amplification_files/figure-html/fig-xor-hard-on-share-1.png)](hardness-amplification_files/figure-html/fig-xor-hard-on-share-1.png "Figure 1: Smallest share of the four inputs on which a circuit of size at most S is wrong about the exclusive or of two bits. The function is \delta-hard for size S when \delta is at most the height of the point at S.")
>
> Figure 1: Smallest share of the four inputs on which a circuit of size at most $S$ is wrong about the exclusive or of two bits. The function is $\delta$-hard for size $S$ when $\delta$ is at most the height of the point at $S$.

> **NOTE:**
>
> *Remark 1* (Three levels of hardness). Three choices of $\delta$ in [Definition 1](#def-hard-on-share) have names of their own:
>
> - *Worst-case hardness* is the case $\delta = 2^{-n}$, as for the AND of $n$ bits against [circuits](circuits.llms.md#def-boolean-circuit) too small to compute it. Each circuit of [size](circuits.llms.md#def-circuit-size) at most $S$ is wrong on at least one input, and maybe on only one.
> - *Mild hardness* is the case of a fixed small $\delta$, such as $0.01$.
> - *Strong hardness* is the case in which $\delta$ is close to $1/2$. A circuit with a constant output can be right on at least half of the inputs, so $\delta$ cannot exceed $1/2$ unless even that circuit is larger than $S$. A function with [average-case hardness](pseudorandom-generators.llms.md#def-average-case-hardness) $H$ is $(1/2 - 1/H)$-hard for size $H$.

# 2 Guessing an exclusive or

> **NOTE:**
>
> **Proposition 1 (The exclusive or of many unsure guesses is almost a coin toss)** Let $k$ be a positive integer, and let $\delta$ be a number in $[0, 1/2]$. Suppose that $k$ unknown bits are guessed, that each guess is wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\delta$, and that the $k$ events that a guess is wrong are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). Then the [exclusive or](circuits.llms.md#exm-xor-circuit) of the $k$ guesses equals the exclusive or of the $k$ bits with probability
>
> $$\frac{1}{2} + \frac{(1 - 2 \delta)^k}{2}
> \tag{2}$$
>
> (adapted from [Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Each wrong guess changes the [exclusive or](circuits.llms.md#exm-xor-circuit) of the guesses once. So the exclusive or is right exactly when the number of wrong guesses is [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd). Let $p$ denote the [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) of that event.
>
> For $i = 1, \dots, k$, let $W_i$ be $-1$ if guess $i$ is wrong, and $1$ if it is right. Its mean is
>
> $$\begin{aligned}
> {\mathbb{E}\mathopen{}\left[W_i\right]\mathclose{}} &= (1 - \delta) - \delta \\
> &= 1 - 2 \delta.
> \end{aligned}
> \tag{3}$$
>
> The product $W_1 \cdots W_k$ is $1$ if the number of wrong guesses is even, and $-1$ if it is [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd), so its mean is $p - (1 - p) = 2p - 1$. The mean of a product of [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) variables is the product of their means. So
>
> $$\begin{aligned}
> 2p - 1 &= {\mathbb{E}\mathopen{}\left[W_1 \cdots W_k\right]\mathclose{}} \\
> &= (1 - 2 \delta)^k.
> \end{aligned}
> \tag{4}$$
>
> Solving for $p$ gives [Equation 2](#eq-xor-of-guesses).

> **NOTE:**
>
> **Example 2 (Guesses that are wrong one time in ten)** Let each guess be wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $\delta = 0.1$. For $k = 2$, the [exclusive or](circuits.llms.md#exm-xor-circuit) is right when both guesses are right or both are wrong, which has probability
>
> $$0.9^2 + 0.1^2 = 0.82.
> \tag{5}$$
>
> [Proposition 1](#prp-xor-of-guesses) gives the same number, $1/2 + 0.8^2 / 2 = 0.82$. For $k = 10$ the probability is 0.554, and for $k = 30$ it is 0.5006, which is almost the $0.5$ of a coin toss. [Figure 2](#fig-xor-of-guesses) shows three values of $\delta$.
>
> Show code
>
> ``` downlit
> guess_grid <- tidyr::expand_grid(
>   copies = 1:60,
>   delta = c(0.02, 0.1, 0.25)
> )
> guess_curves <- dplyr::mutate(
>   guess_grid,
>   right = xor_right(copies, delta = delta),
>   delta = factor(delta)
> )
>
> ggplot2::ggplot(
>   guess_curves,
>   ggplot2::aes(x = copies, y = right, color = delta, shape = delta)
> ) +
>   ggplot2::geom_hline(yintercept = 1 / 2, linetype = "dotted") +
>   ggplot2::geom_point() +
>   ggplot2::labs(
>     x = "number of guesses k",
>     y = "probability of a right exclusive or",
>     color = "delta",
>     shape = "delta"
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Three falling sets of points against k from 1 to 60. All stay above one half. For delta 0.25 the points reach one half by about k equal to 8, for delta 0.1 by about k equal to 25, and for delta 0.02 they are still near 0.54 at k equal to 60.](hardness-amplification_files/figure-html/fig-xor-of-guesses-1.png)](hardness-amplification_files/figure-html/fig-xor-of-guesses-1.png "Figure 2: Probability that the exclusive or of k independent guesses is right, when each guess is wrong with probability \delta. The dotted line is the 1/2 of a coin toss.")
>
> Figure 2: Probability that the exclusive or of $k$ independent guesses is right, when each guess is wrong with probability $\delta$. The dotted line is the $1/2$ of a coin toss.

> **NOTE:**
>
> **Definition 2 (Exclusive or of k copies)** Let $k$ and $n$ be positive integers, let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$, and let $\oplus$ denote the [exclusive or](circuits.llms.md#exm-xor-circuit) of two bits. The $k$-fold exclusive or $f^{\oplus k}$ of $f$ is the function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{n k}$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ that applies $f$ to $k$ separate [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of $n$ bits:
>
> $$f^{\oplus k}(x_1, \dots, x_k) = f(x_1) \oplus \cdots \oplus f(x_k)
> \tag{6}$$
>
> (adapted from [Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 3 (Two copies of AND)** Let $f(x)$ be the AND of the two bits of $x$. A [circuit](circuits.llms.md#def-boolean-circuit) that always outputs $0$ is wrong about $f$ on one input of the four, $11$, so on a share $1/4$ of the inputs.
>
> The $2$-fold exclusive or $f^{\oplus 2}(x_1, x_2)$ is $1$ when exactly one of $x_1$ and $x_2$ is $11$. [Figure 3](#fig-xor-power) shows its 16 values. Six of them are $1$, so always answering $0$ is wrong on a share $6/16 = 3/8$ of the inputs. [Proposition 1](#prp-xor-of-guesses) with $\delta = 1/4$ and $k = 2$ gives the same share:
>
> $$1 - \mathopen{}\left(\frac{1}{2} + \frac{1}{2} \cdot\mathopen{}\left(1 - \frac{2}{4}\right)\mathclose{}^2\right)\mathclose{} = \frac{3}{8}
> \tag{7}$$
>
> Show code
>
> ``` downlit
> strings <- c("00", "01", "10", "11")
> xor_grid <- tidyr::expand_grid(first = strings, second = strings)
> xor_values <- dplyr::mutate(
>   xor_grid,
>   value = factor(as.integer(xor(first == "11", second == "11")))
> )
>
> ggplot2::ggplot(
>   xor_values,
>   ggplot2::aes(x = first, y = second, fill = value)
> ) +
>   ggplot2::geom_tile(color = "gray50") +
>   ggplot2::geom_text(ggplot2::aes(label = value)) +
>   ggplot2::scale_fill_manual(values = c("white", "lightblue")) +
>   ggplot2::coord_equal() +
>   ggplot2::labs(
>     x = expression("first string," ~ x[1]),
>     y = expression("second string," ~ x[2])
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "none")
> ```
>
> [![A 4 by 4 grid of zeros and ones. The ones fill the row and the column of the string 11, except the corner where both strings are 11, which holds a zero.](hardness-amplification_files/figure-html/fig-xor-power-1.png)](hardness-amplification_files/figure-html/fig-xor-power-1.png "Figure 3: The 2-fold exclusive or of the AND of two bits, for each pair of two-bit strings x_1 and x_2.")
>
> Figure 3: The $2$-fold exclusive or of the AND of two bits, for each pair of two-bit strings $x_1$ and $x_2$.

> **NOTE:**
>
> *Remark 2* (A circuit does not have to guess one bit at a time). [Proposition 1](#prp-xor-of-guesses) suggests that $f^{\oplus k}$ is much harder than $f$, but it does not prove it. A [circuit](circuits.llms.md#def-boolean-circuit) for $f^{\oplus k}$ reads all $k$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) at once. It need not form a guess of each $f(x_i)$, and nothing makes its errors on different strings [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt).
>
> [Lemma 1](#lem-hardcore), later on this page, gets around this problem. It finds a part of the inputs on which every small circuit does little better than a coin toss.

# 3 The hard part of the inputs

> **NOTE:**
>
> **Definition 3 (Density of a distribution on strings)** Let $n$ be a positive integer, let $\gamma$ be a number in $(0, 1]$, and let $X$ be a random [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. The [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $X$ has **density at least** $\gamma$ if
>
> $${\Pr\mathopen{}\left(X = x\right)\mathclose{}} \le \frac{1}{\gamma 2^n}
> \quad \text{for every } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n
> \tag{8}$$
>
> (adapted from [Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 4 (Three distributions on strings of three bits)** A [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from a set of $m$ strings takes each of them with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/m$, so its [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) has [density at least](#def-distribution-density) $m / 2^n$. [Figure 4](#fig-distribution-density) shows three sets of strings of $n = 3$ bits:
>
> - all $8$ strings, with density at least $1$
> - $4$ strings, with density at least $1/2$
> - $1$ string, with density at least $1/8$
>
> A distribution of low density may put all its weight on a few strings.
>
> Show code
>
> ``` downlit
> all_strings <- c("000", "001", "010", "011", "100", "101", "110", "111")
> set_sizes <- c(8, 4, 1)
> density_labels <- c("density 1", "density 1/2", "density 1/8")
> density_grid <- tidyr::expand_grid(
>   set_size = set_sizes,
>   rank = seq_along(all_strings)
> )
> density_bars <- dplyr::mutate(
>   density_grid,
>   string = all_strings[rank],
>   probability = ifelse(rank > 8 - set_size, 1 / set_size, 0),
>   panel = factor(set_size, levels = set_sizes, labels = density_labels)
> )
>
> ggplot2::ggplot(density_bars, ggplot2::aes(x = string, y = probability)) +
>   ggplot2::geom_col(fill = "gray60") +
>   ggplot2::geom_hline(
>     ggplot2::aes(yintercept = 1 / set_size),
>     linetype = "dashed"
>   ) +
>   ggplot2::facet_wrap(ggplot2::vars(panel)) +
>   ggplot2::labs(x = "string", y = "probability") +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(axis.text.x = ggplot2::element_text(angle = 90))
> ```
>
> [![Three bar charts over the eight strings of three bits. In the first, all bars have height one eighth. In the second, four bars have height one quarter. In the third, one bar has height one. Each dashed line touches the tops of the bars.](hardness-amplification_files/figure-html/fig-distribution-density-1.png)](hardness-amplification_files/figure-html/fig-distribution-density-1.png "Figure 4: Uniform distributions on sets of 8, 4, and 1 strings of three bits. The dashed line in each panel is the largest probability that the density in its title allows.")
>
> Figure 4: Uniform distributions on sets of 8, 4, and 1 strings of three bits. The dashed line in each panel is the largest probability that the density in its title allows.

> **NOTE:**
>
> **Theorem 1 (The order of play does not matter in a zero-sum game)** Let $r$ and $c$ be positive integers, and let ${a_{i j}}$ be a real number for each $i = 1, \dots, r$ and $j = 1, \dots, c$. In a zero-sum game, player A picks $i$ and player B picks $j$, and then B pays A the amount ${a_{i j}}$. Suppose that the player who goes first may pick at random, with [probabilities](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) that the other player knows. Then A does equally well by going first and by going second:
>
> $$\min_{q} \max_{i} \sum_{j=1}^{c} {a_{i j}} q_j
> = \max_{p} \min_{j} \sum_{i=1}^{r} p_i {a_{i j}}
> \tag{9}$$
>
> Here $q = (q_1, \dots, q_c)$ and $p = (p_1, \dots, p_r)$ range over the lists of nonnegative numbers that sum to $1$. On the left side B goes first, and on the right side A does (von Neumann’s minimax theorem, [Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

> **NOTE:**
>
> **Example 5 (Guessing which hand holds the coin)** One player hides a coin in hand $1$ or hand $2$, and the other player names a hand. Let ${a_{i j}}$ be $1$ if the guess $i$ is the hand $j$ that holds the coin, and $0$ otherwise.
>
> - The hider picks hand $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $q_1$. The best guess then wins with probability $\max{\mathopen{}\left\{q_1, 1 - q_1\right\}\mathclose{}}$.
> - The guesser names hand $1$ with probability $p_1$. The best hiding place then lets the guess win with probability $\min{\mathopen{}\left\{p_1, 1 - p_1\right\}\mathclose{}}$.
>
> Both sides of [Equation 9](#eq-minimax) are $1/2$, as [Figure 5](#fig-minimax) shows.
>
> Show code
>
> ``` downlit
> hand_grid <- tidyr::expand_grid(
>   hand_one = c(0, 0.5, 1),
>   player = c("hider goes first", "guesser goes first")
> )
> hand_values <- dplyr::mutate(
>   hand_grid,
>   win = ifelse(
>     player == "hider goes first",
>     pmax(hand_one, 1 - hand_one),
>     pmin(hand_one, 1 - hand_one)
>   )
> )
>
> ggplot2::ggplot(
>   hand_values,
>   ggplot2::aes(x = hand_one, y = win, color = player, linetype = player)
> ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::labs(
>     x = "probability of hand 1 for the player who goes first",
>     y = "probability of a right guess",
>     color = NULL,
>     linetype = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two bent lines against the probability of hand 1. The upper line falls from 1 to one half and rises back to 1. The lower line rises from 0 to one half and falls back to 0. They touch at one half.](hardness-amplification_files/figure-html/fig-minimax-1.png)](hardness-amplification_files/figure-html/fig-minimax-1.png "Figure 5: Probability that the guess is right, when the other player answers in the best way. The lowest point of the upper curve and the highest point of the lower curve are the two sides of the minimax theorem.")
>
> Figure 5: Probability that the guess is right, when the other player answers in the best way. The lowest point of the upper curve and the highest point of the lower curve are the two sides of the minimax theorem.

> **NOTE:**
>
> **Lemma 1 (A hard function is almost random on some large part of its inputs)** Let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ that is $\delta$-hard for size $S$, for a number $\delta$ in $(0, 1/2]$, and let $\varepsilon$ be a number in $(0, 1/2)$. Let $t$ be an [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) integer with
>
> $$t \ge \frac{1}{2 \varepsilon^2} {\ln\mathopen{}\left(\frac{2}{\delta}\right)\mathclose{}},
> \tag{10}$$
>
> let $M_t$ denote the [size](circuits.llms.md#def-circuit-size) of the smallest [Boolean circuit](circuits.llms.md#def-boolean-circuit) that outputs the majority of its $t$ input bits, and let $S'$ be an integer that is at least $n$ and for which $t S' + M_t$ is at most $S$. Then some random [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $X$ in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$, whose [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) has [density at least](#def-distribution-density) $\delta / 2$, makes $f$ look almost random to small [circuits](circuits.llms.md#def-boolean-circuit):
>
> $${\Pr\mathopen{}\left(C(X) = f(X)\right)\mathclose{}} \le \frac{1}{2} + \varepsilon
> \tag{11}$$
>
> for every Boolean circuit $C$ with $n$ inputs and size at most $S'$ (Impagliazzo’s hardcore lemma, [Impagliazzo 1995](#ref-impagliazzo1995hardcore); adapted from [Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. **A game.** Finitely many functions from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ are computed by a [circuit](circuits.llms.md#def-boolean-circuit) of size at most $S'$. Let $g_1, \dots, g_r$ denote them. Let $m$ be the smallest integer that is at least $\delta 2^n / 2$, and let $T_1, \dots, T_c$ be the sets of $m$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) in ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$. Let ${a_{i j}}$ denote the share of the strings $x$ in $T_j$ with $g_i(x) = f(x)$.
>
> For a list $q$ as in [Theorem 1](#thm-minimax), draw a set $T_j$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $q_j$, and then draw $X$ [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from that set. Each string has probability at most $1/m$, which is at most $2 / (\delta 2^n)$, so the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $X$ has [density at least](#def-distribution-density) $\delta / 2$. By the [law of total probability](https://morrison-lab.github.io/pds/probability-basics.html#thm-total-prob),
>
> $${\Pr\mathopen{}\left(g_i(X) = f(X)\right)\mathclose{}} = \sum_{j=1}^{c} {a_{i j}} q_j.
> \tag{12}$$
>
> So [Equation 11](#eq-hardcore) holds for some such $X$ if the left side of [Equation 9](#eq-minimax) is at most $1/2 + \varepsilon$. [Theorem 1](#thm-minimax) says that the two sides are equal. So we bound the right side instead: for each list $p$, we need a set $T_j$ with
>
> $$\sum_{i=1}^{r} p_i {a_{i j}} \le \frac{1}{2} + \varepsilon.
> \tag{13}$$
>
> **Strings that a random circuit gets wrong.** Fix a list $p$, and let $G$ be a random function that equals $g_i$ with probability $p_i$. Call a string $x$ *good* if ${\Pr\mathopen{}\left(G(x) = f(x)\right)\mathclose{}} > 1/2 + \varepsilon$, and *bad* otherwise. If at least $m$ strings are bad, then let $T_j$ be a set of $m$ bad strings. The left side of [Equation 13](#eq-hardcore-goal) is the average of ${\Pr\mathopen{}\left(G(x) = f(x)\right)\mathclose{}}$ over the strings $x$ in $T_j$, so [Equation 13](#eq-hardcore-goal) holds.
>
> **A majority vote.** Suppose instead that fewer than $m$ strings are bad. Since $m$ is the smallest integer that is at least $\delta 2^n / 2$, the bad strings are fewer than a share $\delta / 2$ of all strings. Draw $G_1, \dots, G_t$ [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt), each with the distribution of $G$, and let $V(x)$ be the majority of $G_1(x), \dots, G_t(x)$.
>
> Let $x$ be good. Each vote $G_s(x)$ is wrong with the same probability, which is less than $1/2 - \varepsilon$. If $V(x)$ is wrong, more than half of the votes are wrong, so the share of wrong votes is above its mean by at least $\varepsilon$. By [Hoeffding’s inequality](https://morrison-lab.github.io/pds/limit-theorems.html#thm-hoeffding) and [Equation 10](#eq-hardcore-votes),
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(V(x) \ne f(x)\right)\mathclose{}} &\le \text{e}^{-2 t \varepsilon^2} \\
> &\le \frac{\delta}{2}.
> \end{aligned}
> \tag{14}$$
>
> Let $Q$ denote the share of all strings on which $V$ is wrong. The bad strings add less than $\delta / 2$ to its mean, and the good strings add at most $\delta / 2$, so
>
> $${\mathbb{E}\mathopen{}\left[Q\right]\mathclose{}} < \delta.
> \tag{15}$$
>
> A random share cannot always be at least $\delta$ when its mean is less than $\delta$. So for some fixed choice of the $t$ functions, their majority is wrong on a share less than $\delta$ of the strings.
>
> **The contradiction.** Take a circuit of size at most $S'$ for each of those $t$ functions. Let them share the $n$ input vertices, and use their outputs as the inputs of the smallest majority circuit. The result has size at most $t S' + M_t$, which is at most $S$. It is wrong on a share less than $\delta$ of the strings, which contradicts [Equation 1](#eq-hard-on-share). So at least $m$ strings are bad for every list $p$.

> **NOTE:**
>
> **Example 6 (Extra weight on the input that breaks the best circuit)** [Lemma 1](#lem-hardcore) does not apply to a function of two bits, because the [circuits](circuits.llms.md#def-boolean-circuit) it needs are large enough to compute every such function. Two bits still show the idea. Let $f$ be the [exclusive or](circuits.llms.md#exm-xor-circuit) of $x_1$ and $x_2$, and take only the circuits of [size](circuits.llms.md#def-circuit-size) at most $3$. They compute the eight functions in [Figure 6](#fig-hardcore).
>
> - On a uniform input, OR is right with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) 0.75. It is wrong only on the input $11$.
> - Let $X$ be $11$ with probability $2/5$, and each other input with probability $1/5$. No circuit is then right with probability above 0.6.
>
> No [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) has probability above $2/5$, so the [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) of $X$ has [density at least](#def-distribution-density) $5/8$.
>
> Show code
>
> ``` downlit
> hardcore_points <- tibble::tibble(
>   circuit = rep(names(right_on), times = 2),
>   right = c(right_even, right_hard),
>   input = rep(c("uniform", "extra weight on 11"), each = 8)
> )
>
> ggplot2::ggplot(
>   hardcore_points,
>   ggplot2::aes(x = right, y = circuit, color = input, shape = input)
> ) +
>   ggplot2::geom_vline(xintercept = 1 / 2, linetype = "dotted") +
>   ggplot2::geom_point(size = 3) +
>   ggplot2::labs(
>     x = "probability of a right answer",
>     y = "function computed",
>     color = NULL,
>     shape = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two points for each of eight functions. On a uniform input, six functions are at 0.5, AND is at 0.25, and OR is at 0.75. With extra weight on 11, no point is above 0.6. OR, the constant 0, NOT x1 and NOT x2 are at 0.6, the constant 1, x1 and x2 are at 0.4, and AND is at 0.2.](hardness-amplification_files/figure-html/fig-hardcore-1.png)](hardness-amplification_files/figure-html/fig-hardcore-1.png "Figure 6: Probability that each function that a circuit of size at most 3 computes is right about the exclusive or of two bits, on a uniform input and on the input X with extra weight on 11. The dotted line is the 1/2 of a coin toss.")
>
> Figure 6: Probability that each function that a circuit of size at most $3$ computes is right about the exclusive or of two bits, on a uniform input and on the input $X$ with extra weight on $11$. The dotted line is the $1/2$ of a coin toss.

> **NOTE:**
>
> *Remark 3* (The contrapositive of the hardcore lemma is boosting). The contrapositive of [Lemma 1](#lem-hardcore) is about learning. Its hypothesis is that on every [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) with [density at least](#def-distribution-density) $\delta / 2$, some small [circuit](circuits.llms.md#def-boolean-circuit) predicts $f$ a little better than a coin toss. Its conclusion is that the majority vote of some of those circuits predicts $f$ on more than a share $1 - \delta$ of the inputs. Machine learning uses this idea under the name [boosting](@lds:boosting): it turns a weak learner, which does a little better than guessing on any reweighted data set, into a strong one ([Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

# 4 Amplifying mild hardness

> **NOTE:**
>
> **Theorem 2 (Exclusive or turns mild hardness into strong hardness)** Let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ that is $\delta$-hard for size $S$, for a number $\delta$ in $(0, 1/2]$, and let $\varepsilon$ be a number in $(0, 1)$. Let $k$ be a positive integer that is large enough:
>
> $$\mathopen{}\left(1 - \frac{\delta}{2}\right)\mathclose{}^k \le \frac{\varepsilon}{2},
> \tag{16}$$
>
> let $t$ be an [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) integer that is at least $(2 / \varepsilon^2) {\ln\mathopen{}\left(2 / \delta\right)\mathclose{}}$, let $M_t$ denote the [size](circuits.llms.md#def-circuit-size) of the smallest [Boolean circuit](circuits.llms.md#def-boolean-circuit) that outputs the majority of its $t$ input bits, and let $S'$ be an integer that is at least $n$ and for which $t S' + M_t$ is at most $S$. Then small [circuits](circuits.llms.md#def-boolean-circuit) compute the $k$-fold exclusive or $f^{\oplus k}$ little better than a coin toss does:
>
> $${\Pr\mathopen{}\left(C(U_{nk}) = f^{\oplus k}(U_{nk})\right)\mathclose{}} < \frac{1}{2} + \varepsilon
> \tag{17}$$
>
> for every Boolean circuit $C$ with $nk$ inputs and size at most $S' - 1$, where $U_{nk}$ is chosen [uniformly](https://morrison-lab.github.io/pds/probability-basics.html#def-random-choice) from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^{nk}$ (Yao’s XOR lemma, [Goldreich et al. 2011](#ref-goldreich2011yao); adapted from [Arora and Barak 2009, sec. 19.1](#ref-arora2009computational)).

> **NOTE:**
>
> *Proof*. Suppose that a [circuit](circuits.llms.md#def-boolean-circuit) $C$ of size at most $S' - 1$ breaks [Equation 17](#eq-yao-xor). We turn it into a circuit that contradicts [Lemma 1](#lem-hardcore).
>
> **Two sources for each [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string).** [Lemma 1](#lem-hardcore) with $\varepsilon/ 2$ in place of $\varepsilon$ gives a random string $X$ whose [distribution](https://morrison-lab.github.io/pds/random-variables.html#def-distribution) has [density at least](#def-distribution-density) $\delta / 2$, on which no circuit of size at most $S'$ equals $f$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) above $1/2 + \varepsilon/ 2$. Let $Y$ be a random string with
>
> $${\Pr\mathopen{}\left(Y = x\right)\mathclose{}} = \frac{2^{-n} - \frac{\delta}{2} {\Pr\mathopen{}\left(X = x\right)\mathclose{}}}{1 - \frac{\delta}{2}}
> \quad \text{for every } x \in {\mathopen{}\left\{0, 1\right\}\mathclose{}}^n.
> \tag{18}$$
>
> These numbers sum to $1$, and none is negative, by [Equation 8](#eq-distribution-density). Toss a coin that shows heads with probability $\delta / 2$, and take $X$ on heads and $Y$ on tails. By [Equation 18](#eq-yao-rest), each string then has probability $2^{-n}$. So a uniform string can be drawn in this way.
>
> **At least one string comes from the hard part.** Draw the $k$ strings of $U_{nk}$ [independently](https://morrison-lab.github.io/pds/independence.html#def-indpt) in this way, let $B$ be the event that at least one of the $k$ coins shows heads, and let $R$ be the event that $C(U_{nk}) = f^{\oplus k}(U_{nk})$. By [Equation 16](#eq-yao-copies), all $k$ coins show tails with probability at most $\varepsilon/ 2$. So
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(R \cap B\right)\mathclose{}}
> &\ge {\Pr\mathopen{}\left(R\right)\mathclose{}} - \frac{\varepsilon}{2} \\
> &\ge \frac{1}{2} + \frac{\varepsilon}{2}.
> \end{aligned}
> \tag{19}$$
>
> All $k$ coins show tails with positive probability. So $B$ is not certain, and the [conditional probability](https://morrison-lab.github.io/pds/probability-basics.html#def-conditional-prob) of $R$ given $B$ is larger still:
>
> $$\begin{aligned}
> {{\Pr\mathopen{}\left(R \mid B\right)\mathclose{}}} &= \frac{{\Pr\mathopen{}\left(R \cap B\right)\mathclose{}}}{{\Pr\mathopen{}\left(B\right)\mathclose{}}} \\
> &> \frac{1}{2} + \frac{\varepsilon}{2}.
> \end{aligned}
> \tag{20}$$
>
> **Fixing the other strings.** Given $B$, let $J$ be the position of the first coin that shows heads. The $k$ draws are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt). So once $J$ and the values of the other $k - 1$ strings are known, the string at position $J$ still has the distribution of $X$. The probability in [Equation 20](#eq-yao-given-heads) is an average over these cases. So for some position $j$ and some fixed values $x_i$ of the other strings,
>
> $${\Pr\mathopen{}\left(C(x_1, \dots, x_{j-1}, X, x_{j+1}, \dots, x_k) = f(X) \oplus b\right)\mathclose{}} > \frac{1}{2} + \frac{\varepsilon}{2},
> \tag{21}$$
>
> where $b$ is the [exclusive or](circuits.llms.md#exm-xor-circuit) of the $k - 1$ fixed bits $f(x_i)$.
>
> **The contradiction.** Replace the input vertices of $C$ for the fixed strings by constant vertices, which keeps the size. If $b$ is $1$, add a NOT gate after the output, which adds $1$ to the size. The new circuit has $n$ inputs and size at most $S'$, and it equals $f(X)$ with probability above $1/2 + \varepsilon/ 2$. This contradicts [Equation 11](#eq-hardcore), so no such $C$ exists.

> **NOTE:**
>
> **Example 7 (One error in a hundred becomes almost a coin toss)** Suppose that $f$ is $0.01$-hard for size $S$, and that we want a function that no [circuit](circuits.llms.md#def-boolean-circuit) gets right with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.51$ or more. So $\delta = 0.01$ and $\varepsilon= 0.01$.
>
> - **Copies.** [Equation 16](#eq-yao-copies) holds from $k = 1058$ on.
> - **Size.** [Theorem 2](#thm-yao-xor) takes $t = 105,967$. The circuits that it covers are smaller than $S$ by about that factor.
>
> If the $k$ copies were guessed one at a time, with [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) errors, then [Proposition 1](#prp-xor-of-guesses) would give the same $0.51$ from $k = 194$ on. The proof needs about five times as many copies as this ideal case. [Figure 7](#fig-yao-xor) compares the two.
>
> Show code
>
> ``` downlit
> copy_grid <- tidyr::expand_grid(
>   copies = 0:1500,
>   source = c("independent guesses", "Yao's lemma")
> )
> copy_curves <- dplyr::mutate(
>   copy_grid,
>   right = ifelse(
>     source == "independent guesses",
>     1 / 2 + (1 - 2 * mild_delta)^copies / 2,
>     1 / 2 + 2 * (1 - mild_delta / 2)^copies
>   )
> )
> copy_shown <- dplyr::filter(copy_curves, right <= 1)
>
> ggplot2::ggplot(
>   copy_shown,
>   ggplot2::aes(x = copies, y = right, color = source, linetype = source)
> ) +
>   ggplot2::geom_hline(yintercept = 0.51, linetype = "dotted") +
>   ggplot2::geom_line() +
>   ggplot2::labs(
>     x = "number of copies k",
>     y = "probability of a right exclusive or",
>     color = NULL,
>     linetype = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two falling curves against k from 0 to 1500. The solid curve starts at 1 and is below 0.51 before k reaches 200. The dashed curve starts at 1 near k equal to 280 and crosses 0.51 just after k equal to 1050.](hardness-amplification_files/figure-html/fig-yao-xor-1.png)](hardness-amplification_files/figure-html/fig-yao-xor-1.png "Figure 7: Probability of a right exclusive or against the number of copies k, for \delta = 0.01: the largest value that Yao’s lemma allows, 1/2 + 2 (1 - \delta / 2)^k (dashed), and the value for independent guesses (solid). The dotted line is 0.51.")
>
> Figure 7: Probability of a right exclusive or against the number of copies $k$, for $\delta = 0.01$: the largest value that Yao’s lemma allows, $1/2 + 2 (1 - \delta / 2)^k$ (dashed), and the value for independent guesses (solid). The dotted line is $0.51$.

# 5 Functions that are hard on one input

> **NOTE:**
>
> **Example 8 (Yao’s lemma asks for too many copies when one input is hard)** Let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$. Suppose we know only that every [circuit](circuits.llms.md#def-boolean-circuit) of [size](circuits.llms.md#def-circuit-size) at most $S$ is wrong about $f$ on at least one [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string). That string is one of $2^n$, so $f$ is $2^{-n}$-hard for size $S$.
>
> For $n = 20$ and $\varepsilon= 0.01$, [Equation 16](#eq-yao-copies) holds only from about 11.1 million copies on. There are only about 1.0 million strings of 20 [bits](https://morrison-lab.github.io/itds/entropy.html#def-bit). So the input of the $k$-fold exclusive or is longer than a list of all the values of $f$. [Figure 8](#fig-one-hard-input) shows the same for every $n$ up to 20.
>
> Show code
>
> ``` downlit
> copies_long <- tidyr::pivot_longer(
>   hard_input,
>   cols = c("copies", "strings"),
>   names_to = "count"
> )
> copies_shown <- dplyr::mutate(
>   copies_long,
>   count = ifelse(count == "copies", "copies needed", "strings of length n")
> )
>
> ggplot2::ggplot(
>   copies_shown,
>   ggplot2::aes(x = bits, y = value, color = count, shape = count)
> ) +
>   ggplot2::geom_point(size = 2) +
>   ggplot2::scale_y_log10(labels = scales::label_comma()) +
>   ggplot2::labs(
>     x = "string length n (bits)",
>     y = "number of copies or strings",
>     color = NULL,
>     shape = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two rows of points against n from 1 to 20, on a logarithmic vertical axis. Both rise in nearly straight lines. The copies stay about ten times higher than the strings.](hardness-amplification_files/figure-html/fig-one-hard-input-1.png)](hardness-amplification_files/figure-html/fig-one-hard-input-1.png "Figure 8: Copies that Yao’s lemma needs for \varepsilon= 0.01 when f is 2^{-n}-hard, and the number 2^n of strings of length n. The vertical axis is logarithmic.")
>
> Figure 8: Copies that Yao’s lemma needs for $\varepsilon= 0.01$ when $f$ is $2^{-n}$-hard, and the number $2^n$ of strings of length $n$. The vertical axis is logarithmic.

> **NOTE:**
>
> *Remark 4* (Error-correcting codes make one hard input into many). Another step has to come before [Theorem 2](#thm-yao-xor). It turns a function $f$ that is hard on one input into a function $g$ that is hard on a fixed share of its inputs, and it uses an [error-correcting code](https://morrison-lab.github.io/itds/error-correcting-codes.html#def-block-code) ([Arora and Barak 2009, sec. 19.2](#ref-arora2009computational) to 19.4):
>
> - The message is the list of the values of $f$ on all $2^n$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of length $n$.
> - The codeword is the list of the values of $g$, on strings whose length is a constant multiple of $n$.
> - Any two codewords differ in many places. So a list that agrees with the codeword in nearly all places still determines the message.
>
> Suppose that a small [circuit](circuits.llms.md#def-boolean-circuit) computes $g$ on nearly all strings. Its answers are the codeword with a few errors, and decoding them gives the values of $f$. A small circuit cannot read the whole list, so the code needs a decoder that finds one value of $f$ from a few places of the list. With such a decoder, a small circuit for $g$ gives a small circuit that computes $f$ on every string. No small circuit does that when $f$ is hard on one input, so $g$ is mildly hard.

# 6 Exercises

> **NOTE:**
>
> **Exercise 1 (AND in place of exclusive or)** [Theorem 2](#thm-yao-xor) combines copies of a function with [exclusive or](circuits.llms.md#exm-xor-circuit). This exercise combines them with AND. Let $f$ be a function from ${\mathopen{}\left\{0, 1\right\}\mathclose{}}^n$ to ${\mathopen{}\left\{0, 1\right\}\mathclose{}}$ that equals $1$ on exactly half of its inputs, let $k$ be a positive integer, and let $g(x_1, \dots, x_k)$ be the AND of the $k$ bits $f(x_1), \dots, f(x_k)$.
>
> Show that $g$ is not $\delta$-hard for size $nk + 1$ for any $\delta > 2^{-k}$.

> **NOTE:**
>
> *Solution 1*. Let $C$ be the [Boolean circuit](circuits.llms.md#def-boolean-circuit) with $nk$ input vertices and one constant vertex that holds $0$, which is its output. Its [size](circuits.llms.md#def-circuit-size) is $nk + 1$.
>
> The [circuit](circuits.llms.md#def-boolean-circuit) always outputs $0$, so it is wrong exactly when $g = 1$, which means that all $k$ bits $f(x_i)$ are $1$. On a uniform input, the $k$ [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) are [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt), and each bit is $1$ with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2$. So
>
> $$\begin{aligned}
> {\Pr\mathopen{}\left(C(U_{nk}) \ne g(U_{nk})\right)\mathclose{}} &= \mathopen{}\left(\frac{1}{2}\right)\mathclose{}^k \\
> &= 2^{-k}.
> \end{aligned}
> \tag{22}$$
>
> This share is less than $\delta$, so $g$ is not $\delta$-hard for size $nk + 1$. [Figure 9](#fig-and-of-copies) shows the contrast with [exclusive or](circuits.llms.md#exm-xor-circuit): more copies make the AND easier on average.
>
> Show code
>
> ``` downlit
> copy_counts <- tibble::tibble(copies = 1:10)
> combined_grid <- tidyr::expand_grid(
>   copy_counts,
>   combination = c("AND", "exclusive or")
> )
> combined_wrong <- dplyr::mutate(
>   combined_grid,
>   wrong = ifelse(combination == "AND", 2^(-copies), 1 / 2)
> )
>
> ggplot2::ggplot(
>   combined_wrong,
>   ggplot2::aes(
>     x = factor(copies),
>     y = wrong,
>     color = combination,
>     shape = combination
>   )
> ) +
>   ggplot2::geom_point(size = 2) +
>   ggplot2::labs(
>     x = "number of copies k",
>     y = "share of wrong answers",
>     color = NULL,
>     shape = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two sets of points against k from 1 to 10, both starting at one half. The points for AND fall to near zero. The points for exclusive or stay at one half.](hardness-amplification_files/figure-html/fig-and-of-copies-1.png)](hardness-amplification_files/figure-html/fig-and-of-copies-1.png "Figure 9: Share of inputs on which an answer of 0 is wrong, for the AND and for the exclusive or of k bits that are each 1 with probability 1/2.")
>
> Figure 9: Share of inputs on which an answer of $0$ is wrong, for the AND and for the exclusive or of $k$ bits that are each $1$ with probability $1/2$.

> **NOTE:**
>
> **Exercise 2 (Counting the guesses that hide the answer)** Let each of $k$ guesses be wrong with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $0.05$, with [independent](https://morrison-lab.github.io/pds/independence.html#def-indpt) errors.
>
> Find the smallest $k$ for which the [exclusive or](circuits.llms.md#exm-xor-circuit) of the guesses is right with probability at most $0.51$.

> **NOTE:**
>
> *Solution 2*. By [Proposition 1](#prp-xor-of-guesses) with $\delta = 0.05$, the [exclusive or](circuits.llms.md#exm-xor-circuit) is right with [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability) $1/2 + 0.9^k / 2$. This probability is at most $0.51$ exactly when $0.9^k$ is at most $0.02$. Taking logarithms of both sides gives
>
> $$k \ge \frac{{\ln\mathopen{}\left(0.02\right)\mathclose{}}}{{\ln\mathopen{}\left(0.9\right)\mathclose{}}} \approx 37.13,
> \tag{23}$$
>
> so the smallest such $k$ is 38. [Figure 10](#fig-enough-guesses) shows the crossing.
>
> Show code
>
> ``` downlit
> enough_points <- tibble::tibble(
>   copies = 20:50,
>   right = 1 / 2 + 0.9^copies / 2,
>   enough = right <= 0.51
> )
>
> ggplot2::ggplot(
>   enough_points,
>   ggplot2::aes(x = copies, y = right, shape = enough)
> ) +
>   ggplot2::geom_hline(yintercept = 0.51, linetype = "dashed") +
>   ggplot2::geom_point(size = 2) +
>   ggplot2::scale_shape_manual(values = c(1, 16)) +
>   ggplot2::labs(
>     x = "number of guesses k",
>     y = "probability of a right exclusive or"
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "none")
> ```
>
> [![Points fall against k from 20 to 50. They cross the dashed line at 0.51 between k equal to 37 and 38. The points from 38 on are filled.](hardness-amplification_files/figure-html/fig-enough-guesses-1.png)](hardness-amplification_files/figure-html/fig-enough-guesses-1.png "Figure 10: Probability that the exclusive or of k guesses is right, when each guess is wrong with probability 0.05. The dashed line is 0.51, and the filled points are at most 0.51.")
>
> Figure 10: Probability that the exclusive or of $k$ guesses is right, when each guess is wrong with probability $0.05$. The dashed line is $0.51$, and the filled points are at most $0.51$.

# Further reading

> **NOTE:**
>
> - Arora and Barak ([2009, sec. 19.1](#ref-arora2009computational) to 19.4): [Yao’s XOR lemma](hardness-amplification.llms.md#thm-yao-xor), [Impagliazzo’s hardcore lemma](hardness-amplification.llms.md#lem-hardcore), and the [error-correcting codes that make one hard input into many](hardness-amplification.llms.md#rem-codes-amplify). A free draft is on [the authors’ book page](https://theory.cs.princeton.edu/complexity/).

# References

Arora, Sanjeev, and Boaz Barak. 2009. *Computational Complexity: A Modern Approach*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804090>.

Goldreich, Oded, Noam Nisan, and Avi Wigderson. 2011. “On Yao’s XOR-Lemma.” In *Studies in Complexity and Cryptography*, vol. 6650. Lecture Notes in Computer Science. Springer. <https://doi.org/10.1007/978-3-642-22670-0_23>.

Impagliazzo, Russell. 1995. “Hard-Core Distributions for Somewhat Hard Problems.” *Proceedings of IEEE 36th Annual Foundations of Computer Science*, 538–45. <https://doi.org/10.1109/SFCS.1995.492584>.

Back to top
