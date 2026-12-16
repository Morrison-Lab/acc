# Kolmogorov complexity

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-15 18:47:32 (PST)

Shannon [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) measures the information in a random source: how many binary digits, on average, its outcomes need. [Kolmogorov complexity](kolmogorov-complexity.llms.md#def-kolmogorov-complexity) measures the information in one string: the length of the shortest program that prints it. This page defines Kolmogorov complexity, shows that most strings cannot be compressed and that no program computes it, and shows that its expected value per symbol approaches the entropy. It builds on the [entropy](https://morrison-lab.github.io/itds/entropy.html) and [source coding](https://morrison-lab.github.io/itds/source-coding.html) pages in *Information Theory for Data Science*.

## 1 Shortest descriptions

> **NOTE:**
>
> **Definition 1 (Kolmogorov complexity)** Fix a universal computer $U$: a [Turing machine](models-of-computation.llms.md#def-turing-machine), or an interpreter for a programming language, that reads a program $p$, a finite string of binary digits, and either runs forever or [halts](models-of-computation.llms.md#def-turing-machine) and outputs a binary string $U(p)$. Assume no program on which $U$ halts is a proper prefix of another, as happens when $U$ reads its program one digit at a time and must itself decide where the program ends.
>
> The **Kolmogorov complexity** of a binary string $x$ is the length of a shortest program that outputs $x$:
>
> $${K\mathopen{}\left(x\right)\mathclose{}} \stackrel{\text{def}}{=}\min {\mathopen{}\left\{{\mathopen{}\left|p\right|\mathclose{}} : U(p) = x\right\}\mathclose{}},$$
>
> where ${\mathopen{}\left|p\right|\mathclose{}}$ is the number of digits in $p$. This definition follows Cover and Thomas ([2006, sec. 14.2](#ref-cover2006elements)).

> **NOTE:**
>
> **Definition 2 (Conditional Kolmogorov complexity)** Let the universal computer $U$ of [Definition 1](#def-kolmogorov-complexity) also receive an integer $n$ as an input, so that it outputs $U(p, n)$ if it [halts](models-of-computation.llms.md#def-turing-machine) on program $p$. Assume that, for each fixed $n$, no program on which $U$ halts is a proper prefix of another. The **conditional Kolmogorov complexity** of a binary string $x$ given $n$ is
>
> $${K\mathopen{}\left(x \mid n\right)\mathclose{}} \stackrel{\text{def}}{=}\min {\mathopen{}\left\{{\mathopen{}\left|p\right|\mathclose{}} : U(p, n) = x\right\}\mathclose{}}.$$
>
> Cover and Thomas ([2006, sec. 14.2](#ref-cover2006elements)) define it the same way.

> **NOTE:**
>
> **Theorem 1 (The choice of computer changes** $K$ by at most a constant) Let $K_U$ and $K_A$ be the [Kolmogorov complexities](#def-kolmogorov-complexity) and [conditional Kolmogorov complexities](#def-conditional-kolmogorov-complexity) defined with universal computers $U$ and $A$. There is a constant $c_A$, which depends on $U$ and $A$ but not on $x$ or $n$, such that
>
> $$K_U\mathopen{}\left(x\right)\mathclose{} \le K_A\mathopen{}\left(x\right)\mathclose{} + c_A
> \quad \text{and} \quad
> K_U\mathopen{}\left(x \mid n\right)\mathclose{} \le K_A\mathopen{}\left(x \mid n\right)\mathclose{} + c_A$$
>
> for every binary string $x$ and every integer $n$.

> **NOTE:**
>
> *Proof*. Because $U$ is universal, some program $s_A$ makes $U$ simulate $A$: given $s_A$ followed by a program $p$ for $A$, $U$ outputs whatever $A$ outputs on $p$. So if $p$ is a shortest program for $x$ on $A$, then $s_A$ followed by $p$ is a program for $x$ on $U$, and $K_U\mathopen{}\left(x\right)\mathclose{} \le {\mathopen{}\left|s_A\right|\mathclose{}} + {\mathopen{}\left|p\right|\mathclose{}} = K_A\mathopen{}\left(x\right)\mathclose{} + {\mathopen{}\left|s_A\right|\mathclose{}}$. The same program $s_A$ also passes $n$ on to $A$, which gives the conditional bound in the same way. Take $c_A = {\mathopen{}\left|s_A\right|\mathclose{}}$. Cover and Thomas ([2006, sec. 14.2](#ref-cover2006elements)) give this argument in full.

> **NOTE:**
>
> *Remark 1* (Why the choice of computer hardly matters). Applying [Theorem 1](#thm-kolmogorov-invariance) with the roles of $U$ and $A$ swapped gives a constant $c'_A$ with $K_A\mathopen{}\left(x\right)\mathclose{} \le K_U\mathopen{}\left(x\right)\mathclose{} + c'_A$. Together, $\mathopen{}\left|K_U\mathopen{}\left(x\right)\mathclose{} - K_A\mathopen{}\left(x\right)\mathclose{}\right|\mathclose{} \le \max(c_A, c'_A)$ for every $x$, and in the same way $\mathopen{}\left|K_U\mathopen{}\left(x \mid n\right)\mathclose{} - K_A\mathopen{}\left(x \mid n\right)\mathclose{}\right|\mathclose{} \le \max(c_A, c'_A)$ for every $x$ and $n$. The constant can be large, so the complexity of one short string means little, but statements about how ${K\mathopen{}\left(x\right)\mathclose{}}$ grows with the length of $x$ do not depend on the computer. From here on, $U$ is fixed and dropped from the notation.

> **NOTE:**
>
> **Theorem 2 (A string is never much more complex than its length)** There is a constant $c$ such that every binary string $x$ of length $n$ has
>
> $${K\mathopen{}\left(x \mid n\right)\mathclose{}} \le n + c$$
>
> and, when $n \ge 1$,
>
> $${K\mathopen{}\left(x\right)\mathclose{}} \le n + 2 \log_2 n + c.$$

> **NOTE:**
>
> *Proof*. For the first bound, the program “print the next $n$ digits” followed by the $n$ digits of $x$ outputs $x$. Because $U$ is given $n$, the program needs no marker to show where it ends, and its fixed part has some length $c_1$. So ${K\mathopen{}\left(x \mid n\right)\mathclose{}} \le n + c_1$.
>
> For the second bound, the program must also describe $n$ in a way that shows where the description ends. Write $n$ in binary, which takes $\mathopen{}\left\lfloor\log_2 n\right\rfloor\mathclose{} + 1$ digits, repeat each digit twice, and end with the pair $01$. This takes $2 \mathopen{}\left\lfloor\log_2 n\right\rfloor\mathclose{} + 4 \le 2 \log_2 n + 4$ digits. A program that reads this description of $n$ and then prints the next $n$ digits has length at most $n + 2 \log_2 n + 4 + c_2$ for a constant $c_2$. Take $c = \max(c_1, c_2 + 4)$. Cover and Thomas ([2006, sec. 14.2](#ref-cover2006elements)) prove both bounds.

> **NOTE:**
>
> **Example 1 (Simple strings)**  
>
> - For $n \ge 1$, the string $x$ of $n$ zeros has ${K\mathopen{}\left(x \mid n\right)\mathclose{}} \le c$ for a constant $c$, since the program “print $n$ zeros” does not grow with $n$. Without $n$ given, the program must also describe $n$, and the proof of [Theorem 2](#thm-kolmogorov-upper-bound) gives ${K\mathopen{}\left(x\right)\mathclose{}} \le 2 \log_2 n + c'$.
>
> - The string $x = 0101\ldots01$ of length $n$, for even $n \ge 2$, also has ${K\mathopen{}\left(x \mid n\right)\mathclose{}} \le c$, since the program “print $01$ until $n$ digits are printed” does not grow with $n$. Half its digits are ones, as expected of $n$ fair coin flips.
>
> - The string $x$ of the first $n$ binary digits of $\pi$ also has ${K\mathopen{}\left(x \mid n\right)\mathclose{}} \le c$: a fixed program computes as many digits of $\pi$ as asked. The digits show no obvious pattern, yet they are as compressible as a string of zeros.
>
> [Figure 1](#fig-simple-strings-compressed) compresses the string of zeros, the string $0101\ldots01$, and, for contrast, a string of $n$ fair coin flips, each written one character per digit, with base R’s [`memCompress()`](https://rdrr.io/r/base/memCompress.html) and the xz method.
>
> Show code
>
> ``` downlit
> set.seed(201)
> compressed_bytes <- function(digits) {
>   length(memCompress(charToRaw(paste(digits, collapse = "")), type = "xz"))
> }
> string_of <- function(kind, n) {
>   switch(kind,
>     zeros = rep(0L, n),
>     alternating = rep(c(0L, 1L), length.out = n),
>     `coin flips` = as.integer(stats::runif(n) < 0.5)
>   )
> }
>
> compression <- tidyr::expand_grid(
>   n = 2^(10:20),
>   kind = c("zeros", "alternating", "coin flips")
> ) |>
>   dplyr::mutate(
>     bytes = mapply(function(k, m) compressed_bytes(string_of(k, m)), kind, n)
>   )
>
> ggplot2::ggplot(compression, ggplot2::aes(x = n, y = bytes, color = kind)) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::geom_point() +
>   ggplot2::scale_x_log10(labels = scales::label_comma()) +
>   ggplot2::scale_y_log10(labels = scales::label_comma()) +
>   ggplot2::labs(x = "string length n", y = "compressed bytes", color = NULL) +
>   ggplot2::theme_minimal()
> ```
>
> [![Log-log plot of compressed bytes against string length n from 1,024 to about 1 million. The curves for n zeros and for 0101 repeated lie almost on top of each other and rise slowly from about 75 to about 280 bytes, while the curve for fair coin flips rises along a straight line.](kolmogorov-complexity_files/figure-html/fig-simple-strings-compressed-1.png)](kolmogorov-complexity_files/figure-html/fig-simple-strings-compressed-1.png "Figure 1: Compressed length in bytes of three strings of n binary digits, one character per digit, compressed with xz, on logarithmic axes. The two patterned strings stay below 300 bytes, while the coin flips grow in proportion to n.")
>
> Figure 1: Compressed length in bytes of three strings of $n$ binary digits, one character per digit, compressed with xz, on logarithmic axes. The two patterned strings stay below 300 bytes, while the coin flips grow in proportion to $n$.

## 2 Incompressible strings

> **NOTE:**
>
> **Theorem 3 (Most strings are incompressible)** Let $n \ge 1$ and $0 \le k \le n$ be integers. Fewer than $2^{n-k}$ of the $2^n$ binary strings of length $n$ satisfy ${K\mathopen{}\left(x \mid n\right)\mathclose{}} < n - k$. In particular, at least one string of length $n$ has ${K\mathopen{}\left(x \mid n\right)\mathclose{}} \ge n$.

> **NOTE:**
>
> *Proof*. There are $2^j$ binary strings of length $j$, so the number of programs of length less than $n - k$ is
>
> $$\sum_{j=0}^{n-k-1} 2^j = 2^{n-k} - 1,$$
>
> where the sum is empty, and equal to $0$, when $k = n$.
>
> Given $n$, each program outputs at most one string, so at most $2^{n-k} - 1$ strings $x$ have a program shorter than $n - k$. With $k = 0$, at most $2^n - 1$ of the $2^n$ strings of length $n$ have ${K\mathopen{}\left(x \mid n\right)\mathclose{}} < n$, which leaves at least one with ${K\mathopen{}\left(x \mid n\right)\mathclose{}} \ge n$.

> **NOTE:**
>
> *Remark 2* (Incompressible strings look random). By [Theorem 3](#thm-incompressible-strings), if $x$ is drawn uniformly from the strings of length $n$, for example by $n$ fair coin flips, then ${\Pr\mathopen{}\left({K\mathopen{}\left(x \mid n\right)\mathclose{}} < n - k\right)\mathclose{}} < 2^{n-k} / 2^n = 2^{-k}$. So a string of $n$ fair coin flips can be compressed by more than $k$ digits with probability less than $2^{-k}$. A string with ${K\mathopen{}\left(x \mid n\right)\mathclose{}} \ge n$ has no description shorter than itself. Li and Vitányi ([2019, chap. 2](#ref-li2019introduction)) call a string random when it is incompressible in this sense, for a variant of $K$ whose programs need not be prefix-free. A proof can pick an incompressible string and show that some property must hold for it, or else the string would have a short description. Li and Vitányi ([2019, chap. 6](#ref-li2019introduction)) call this the *incompressibility method*.

## 3 Kolmogorov complexity is uncomputable

> **NOTE:**
>
> **Theorem 4 (Kolmogorov complexity cannot be computed)** No program takes a binary string $x$ as input and outputs ${K\mathopen{}\left(x\right)\mathclose{}}$.

> **NOTE:**
>
> *Proof*. Suppose a program $Q$ [halts](models-of-computation.llms.md#def-turing-machine) on every binary string $x$ and outputs ${K\mathopen{}\left(x\right)\mathclose{}}$. For each integer $m \ge 1$, consider the program $P_m$ that does the following: list binary strings in order of length, and in lexicographic order within each length, use $Q$ to compute ${K\mathopen{}\left(x\right)\mathclose{}}$ for each one, and output the first $x$ with ${K\mathopen{}\left(x\right)\mathclose{}} \ge m$. Such an $x$ exists, because fewer than $2^m$ programs are shorter than $m$, so $P_m$ halts, and its output $x$ has ${K\mathopen{}\left(x\right)\mathclose{}} \ge m$.
>
> The program $P_m$ consists of a fixed part, of some length $c$, and a description of $m$ that shows where it ends, which the proof of [Theorem 2](#thm-kolmogorov-upper-bound) writes in at most $2 \log_2 m + 4$ digits. So the output $x$ of $P_m$ also has ${K\mathopen{}\left(x\right)\mathclose{}} \le 2 \log_2 m + 4 + c$, and together
>
> $$m \le {K\mathopen{}\left(x\right)\mathclose{}} \le 2 \log_2 m + 4 + c.$$
>
> The left side grows faster than the right, so this fails once $m$ is large enough, and no such $Q$ exists. The argument formalizes the Berry paradox, “the smallest positive integer not definable in under sixty letters”, and Cover and Thomas ([2006, chap. 14](#ref-cover2006elements)) discuss why $K$ cannot be computed.

## 4 Kolmogorov complexity and entropy

> **NOTE:**
>
> **Theorem 5 (Expected Kolmogorov complexity per symbol approaches the entropy)** Let $X_1, X_2, \ldots$ be independent copies of a random variable $X$ that takes values in a finite set $\mathcal{X}$, each value written as a different binary string of one fixed length, and let ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ be the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of $X$ with base-2 logarithms. Write $X^n = (X_1, \ldots, X_n)$. There is a constant $c$, which depends on $\mathcal{X}$ and $U$ but not on $n$, such that, for every $n \ge 1$,
>
> $${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}
> \le \frac{1}{n} {\mathbb{E}\mathopen{}\left[{K\mathopen{}\left(X^n \mid n\right)\mathclose{}}\right]\mathclose{}}
> \le {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} + \frac{(\mathopen{}\left|\mathcal{X}\right|\mathclose{} - 1) \log_2 n}{n} + \frac{c}{n}.$$
>
> So $\frac{1}{n} {\mathbb{E}\mathopen{}\left[{K\mathopen{}\left(X^n \mid n\right)\mathclose{}}\right]\mathclose{}} \to {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ as $n \to \infty$. This result is Theorem 14.3.1 of Cover and Thomas ([2006](#ref-cover2006elements)).

> **NOTE:**
>
> *Proof*. For the lower bound, send each outcome $x^n$ of $X^n$ to a shortest program that outputs it given $n$. Different outcomes get different programs, because a program determines its output, and no halting program is a prefix of another, so this assignment is a prefix code for $X^n$, which makes it [uniquely decodable](https://morrison-lab.github.io/itds/source-coding.html#def-uniquely-decodable). Its [expected length](https://morrison-lab.github.io/itds/source-coding.html#def-expected-length) is ${\mathbb{E}\mathopen{}\left[{K\mathopen{}\left(X^n \mid n\right)\mathclose{}}\right]\mathclose{}}$. If $X$ takes only one value with positive probability, then ${\mathbb{H}\mathopen{}\left(X\right)\mathclose{}} = 0$ and the lower bound holds trivially. Otherwise, $X^n$ also takes at least two values with positive probability, and part 1 of the [source coding theorem](https://morrison-lab.github.io/itds/source-coding.html#thm-source-coding) gives ${\mathbb{E}\mathopen{}\left[{K\mathopen{}\left(X^n \mid n\right)\mathclose{}}\right]\mathclose{}} \ge {\mathbb{H}\mathopen{}\left(X^n\right)\mathclose{}}$. Applying the [chain rule for entropy](https://morrison-lab.github.io/itds/entropy.html#thm-entropy-chain-rule) $n - 1$ times, and using that conditioning on independent variables does not change entropy, gives ${\mathbb{H}\mathopen{}\left(X^n\right)\mathclose{}} = n {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$. Dividing by $n$ gives the lower bound.
>
> For the upper bound, Cover and Thomas ([2006, sec. 14.3](#ref-cover2006elements)) describe $x^n$ in two parts: first how many times each value in $\mathcal{X}$ occurs, which takes about $(\mathopen{}\left|\mathcal{X}\right|\mathclose{} - 1) \log_2 n$ digits, then which of the strings with those counts $x^n$ is, which takes about $n {\mathbb{H}\mathopen{}\left(X\right)\mathclose{}}$ digits on average.

> **NOTE:**
>
> **Example 2 (Compressing coin flips)** A general-purpose compressor gives an upper bound on [Kolmogorov complexity](#def-kolmogorov-complexity): a program made of a fixed decompressor and the compressed form of $x$ prints $x$, so ${K\mathopen{}\left(x\right)\mathclose{}}$ is at most the compressed length plus a constant. The code below writes $n = 100{,}000$ independent flips of a coin that lands 1 with probability $p$, one character per flip, compresses them with base R’s [`memCompress()`](https://rdrr.io/r/base/memCompress.html), using the xz and bzip2 methods, and divides each compressed length in bits by $n$. [Figure 2](#fig-compressing-coin-flips) plots the result beside the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of one flip, $-p \log_2 p - (1 - p) \log_2 (1 - p)$.
>
> ``` downlit
> set.seed(201)
> n <- 1e5
> coin_entropy <- function(p) {
>   ifelse(p %in% c(0, 1), 0, -p * log2(p) - (1 - p) * log2(1 - p))
> }
> bits_per_flip <- function(p, type) {
>   flips <- paste(as.integer(stats::runif(n) < p), collapse = "")
>   8 * length(memCompress(charToRaw(flips), type = type)) / n
> }
>
> compression <- tidyr::expand_grid(
>   p = seq(0, 0.5, by = 0.025),
>   method = c("xz", "bzip2")
> ) |>
>   dplyr::mutate(
>     bits = mapply(bits_per_flip, p, method)
>   ) |>
>   dplyr::bind_rows(
>     tibble::tibble(
>       p = seq(0, 0.5, by = 0.005),
>       method = "entropy",
>       bits = coin_entropy(p)
>     )
>   )
>
> ggplot2::ggplot(
>   compression,
>   ggplot2::aes(x = p, y = bits, color = method)
> ) +
>   ggplot2::geom_line(linewidth = 1) +
>   ggplot2::labs(
>     x = "probability p that a flip is 1",
>     y = "bits per flip",
>     color = NULL
>   ) +
>   ggplot2::theme_minimal()
> ```
>
> [![Line plot with p from 0 to 0.5 on the horizontal axis and bits per flip from 0 to about 1.3 on the vertical axis. The entropy curve rises from 0 at p equal to 0 to 1 at p equal to 0.5. The xz and bzip2 curves rise with it and lie above it, ending near 1.15 and 1.3 bits per flip.](kolmogorov-complexity_files/figure-html/fig-compressing-coin-flips-1.png)](kolmogorov-complexity_files/figure-html/fig-compressing-coin-flips-1.png "Figure 2: Compressed length per flip of n = 100{,}000 coin flips, against the probability p that a flip is 1, for two compressors, with the entropy of one flip. Both compressors track the entropy and stay above it.")
>
> Figure 2: Compressed length per flip of $n = 100{,}000$ coin flips, against the probability $p$ that a flip is 1, for two compressors, with the entropy of one flip. Both compressors track the entropy and stay above it.
>
> No compressor can do much better on average. Its compressed length plus a constant is the length of a program that prints the flips, so, by the lower bound in [Theorem 5](#thm-kolmogorov-entropy), its expected compressed length per flip falls below the entropy by at most a constant divided by $n$. These two lose more than that, since each reads one flip as an 8-bit character and neither is designed for coin flips.

> **NOTE:**
>
> *Remark 3* (Entropy describes a distribution; Kolmogorov complexity describes a string). [Entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) is the expected [surprisal](https://morrison-lab.github.io/itds/entropy.html#def-surprisal) of a random variable, so it is a property of a distribution and says nothing about any one outcome. [Kolmogorov complexity](kolmogorov-complexity.llms.md#def-kolmogorov-complexity) is a property of one string and needs no distribution. [Theorem 5](#thm-kolmogorov-entropy) says that the two agree on average, per symbol, for long independent sequences. For a single string they can disagree: the string $0101\ldots01$ in [Example 1](#exm-kolmogorov-simple-strings) has as many ones as zeros, like a typical outcome of fair coin flips, whose entropy is 1 bit per flip, but its Kolmogorov complexity per digit, ${K\mathopen{}\left(x \mid n\right)\mathclose{}}/n \le c/n$, tends to 0.

## 5 Exercises

> **NOTE:**
>
> **Exercise 1 (A string written twice)** For a binary string $x$, let $xx$ be $x$ followed by a second copy of $x$. Show that there is a constant $c$ such that ${K\mathopen{}\left(xx\right)\mathclose{}} \le {K\mathopen{}\left(x\right)\mathclose{}} + c$ for every binary string $x$.

> **NOTE:**
>
> *Solution 1*. Let $p$ be a shortest program that outputs $x$, so ${\mathopen{}\left|p\right|\mathclose{}} = {K\mathopen{}\left(x\right)\mathclose{}}$. Since $U$ can run any program, there is a fixed program part $s$ that reads the program that follows it, runs it on a copy of $U$, and then prints its output twice. Because no halting program is a proper prefix of another, $s$ can tell where $p$ ends. The program $s$ followed by $p$ outputs $xx$, so ${K\mathopen{}\left(xx\right)\mathclose{}} \le {\mathopen{}\left|s\right|\mathclose{}} + {K\mathopen{}\left(x\right)\mathclose{}}$, and $c = {\mathopen{}\left|s\right|\mathclose{}}$ does not depend on $x$.

## Further reading

> **NOTE:**
>
> - Cover and Thomas ([2006, chap. 14](#ref-cover2006elements)): [Kolmogorov complexity](kolmogorov-complexity.llms.md#def-kolmogorov-complexity) and its relation to [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).
> - Li and Vitányi ([2019, 2 and 6](#ref-li2019introduction)): plain and prefix Kolmogorov complexity.

## References

Cover, Thomas M., and Joy A. Thomas. 2006. *Elements of Information Theory*. 2nd ed. Wiley-Interscience. <https://doi.org/10.1002/047174882X>.

Li, Ming, and Paul Vitányi. 2019. *An Introduction to Kolmogorov Complexity and Its Applications*. 4th ed. Springer. <https://doi.org/10.1007/978-3-030-11298-1>.

Back to top
