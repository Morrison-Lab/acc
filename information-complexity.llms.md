# Information complexity

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

Published

Last modified: 2026-12-25 11:00:52 (PST)

[Communication complexity](communication-complexity.llms.md#def-communication-complexity) counts the bits that two parties send each other to compute a function of both their inputs. [Information complexity](#def-information-complexity) measures instead how much the parties must learn about each other’s inputs. It is never larger than the largest number of bits sent, and it can be much smaller. Unlike the number of bits, it adds up exactly over independent problems, so it gives a lower bound on the bits needed to solve many of them at once.

# 1 Protocols with private coins

> **NOTE:**
>
> **Definition 1 (Private-coin protocol)** Let Alice’s input $x$ and Bob’s input $y$ come from two finite sets, and let $R_A$ and $R_B$ be [random variables](https://morrison-lab.github.io/pds/random-variables.html#def-random-variable) with finitely many values. They are drawn independently of each other and of the inputs. Only Alice sees $R_A$, and only Bob sees $R_B$. A **private-coin protocol** follows the rules of a [communication protocol](communication-complexity.llms.md#def-communication-protocol), except that each party’s bits may also depend on that party’s own random variable, and that the output may be any string of a fixed length, and not only a single bit. After the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $h$ of bits has been sent, the next bit $B$ is
>
> $$B =
> \begin{cases}
> a_h(x, R_A) &\text{if Alice sends it}, \\
> b_h(y, R_B) &\text{if Bob sends it}
> \end{cases}
> \tag{1}$$
>
> for some functions $a_h$ and $b_h$ that the rules fix (adapted from [Braverman and Rao 2014, sec. 3.2](#ref-braverman2014information)).

> **NOTE:**
>
> **Example 1 (A noisy answer)**  
>
> Alice holds one bit $x$. Her random variable $R_A$ is $1$ with probability $1/4$ and $0$ otherwise. She sends $x$ if $R_A = 0$, and the opposite bit if $R_A = 1$. The output is the bit that she sends. This one-bit exchange is a [private-coin protocol](#def-private-coin-protocol). On the same input, it can have two different [transcripts](communication-complexity.llms.md#def-transcript). Bob sees the bit that she sends, but he does not see $R_A$, so he cannot be sure of $x$.

# 2 Two measures of information cost

> **NOTE:**
>
> **Definition 2 (Internal information cost)** Let $\pi$ be a [private-coin protocol](#def-private-coin-protocol). Draw the input pair $(X, Y)$ at random from a distribution $\mu$, and let $\Pi$ be the [transcript](communication-complexity.llms.md#def-transcript) of $\pi$ on that pair. The **internal information cost** of $\pi$ under $\mu$ is a sum of two [conditional mutual informations](https://morrison-lab.github.io/itds/chain-rules.html#def-conditional-mutual-information), measured in bits:
>
> $$\mathrm{IC}_\mu(\pi) = {\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}}
> \tag{2}$$
>
> ([Braverman and Rao 2014, sec. 3.2](#ref-braverman2014information)). The first term is what Bob, who knows $Y$, learns about Alice’s input. The second term is what Alice, who knows $X$, learns about Bob’s input.

> **NOTE:**
>
> **Example 2 (The information cost of a protocol for AND)**  
>
> Alice and Bob hold one bit each. Alice sends $x$, and Bob replies with $x \land y$, which is the output. Let the four input pairs be equally likely.
>
> - Bob learns $x$ from the first bit, and before that it was a fair coin to him, so ${\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}} = 1$.
> - If $x = 1$, the reply is $y$, and Alice learns one bit. If $x = 0$, the reply is always $0$, and she learns nothing. Each case has probability $1/2$, so ${\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}} = 1/2$.
>
> The [internal information cost](#def-internal-information-cost) is
>
> $$\begin{aligned}
> \mathrm{IC}_\mu(\pi)
> &= {\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}} \\
> &= 1 + \frac{1}{2} \\
> &= \frac{3}{2},
> \end{aligned}
> \tag{3}$$
>
> which is less than the two bits that are sent.

> **NOTE:**
>
> **Definition 3 (External information cost)** Let $\pi$ be a [private-coin protocol](#def-private-coin-protocol). Draw the input pair $(X, Y)$ at random from a distribution $\mu$, and let $\Pi$ be the [transcript](communication-complexity.llms.md#def-transcript) of $\pi$ on that pair. The **external information cost** of $\pi$ under $\mu$ is the [mutual information](https://morrison-lab.github.io/itds/mutual-information.html#def-mutual-information), in bits, between the pair of inputs and the transcript:
>
> $$\mathrm{IC}^{\mathrm{ext}}_\mu(\pi) = {\mathbb{I}\mathopen{}\left(X, Y ; \Pi\right)\mathclose{}}
> \tag{4}$$
>
> ([Braverman and Rao 2014, sec. 2](#ref-braverman2014information)). It is what an observer learns about the inputs by reading every bit sent and knowing neither input beforehand.

> **NOTE:**
>
> **Example 3 (Telling Bob what he already knows)**  
>
> Let $X$ be a string of $n$ bits, with all $2^n$ strings equally likely, and let $Y = X$. Alice sends her whole input, which is also the output.
>
> Bob already knows it, so he learns nothing. Alice receives nothing, so she learns nothing. The [internal information cost](#def-internal-information-cost) is $0$.
>
> An observer who starts with no knowledge of $X$ learns all $n$ bits of it, so the [external information cost](#def-external-information-cost) is $n$.

# 3 Information is at most communication

> **NOTE:**
>
> **Lemma 1 (Given the sender’s input and the earlier bits, each bit is independent of the receiver’s input)** Let $\pi$ be a [private-coin protocol](#def-private-coin-protocol), with a random input pair $(X, Y)$, and let $h$ be a string of bits after which Alice sends the next bit, $B$. Let $E$ be the event that the bits sent so far are $h$, and suppose that $E$ has positive [probability](https://morrison-lab.github.io/pds/probability-basics.html#def-probability). Given $E$, the [conditional mutual information](https://morrison-lab.github.io/itds/chain-rules.html#def-conditional-mutual-information) of $B$ and Bob’s input is zero:
>
> $${\mathbb{I}\mathopen{}\left(Y ; B \mid X, E\right)\mathclose{}} = 0
> \tag{5}$$
>
> (adapted from [Braverman and Rao 2014, sec. 3.2](#ref-braverman2014information)). The same holds with the two parties exchanged.

> **NOTE:**
>
> *Proof*. Fix inputs $x$ and $y$ for which the bits sent can begin with $h$. Each bit of $h$ that Alice sent depends on $x$, $R_A$, and the bits before it, so all her bits match $h$ exactly when $R_A$ is in some set $S_A(x)$. In the same way, all Bob’s bits match $h$ exactly when $R_B$ is in some set $S_B(y)$. Since $R_A$ and $R_B$ are independent of each other and of the inputs,
>
> $$\begin{aligned}
> &{{\Pr\mathopen{}\left(R_A = r \mid X = x, Y = y, E\right)\mathclose{}}} \\
> &\quad = {{\Pr\mathopen{}\left(R_A = r \mid R_A \in S_A(x), R_B \in S_B(y)\right)\mathclose{}}} \\
> &\quad = {{\Pr\mathopen{}\left(R_A = r \mid R_A \in S_A(x)\right)\mathclose{}}}.
> \end{aligned}
> \tag{6}$$
>
> The last line does not contain $y$. The bit $B$ is $a_h(x, R_A)$, so its distribution given $x$, $y$, and $E$ does not depend on $y$ either. So, given $E$ and $X$, the bit $B$ is independent of $Y$, and [Equation 5](#eq-sender-learns-nothing) follows. The proof for a bit that Bob sends is the same, with the parties exchanged.

> **NOTE:**
>
> **Example 4 (The first bit of the protocol for AND)**  
>
> In the [protocol](#def-private-coin-protocol) of [Example 2](#exm-and-information), Alice sends $x$ first. Given $X = x$, that bit is fixed, so it says nothing to her about $Y$, as [Lemma 1](#lem-sender-learns-nothing) states. All that she learns comes from Bob’s reply.

> **NOTE:**
>
> **Theorem 1 (The internal information cost is at most the external information cost)** For every [private-coin protocol](#def-private-coin-protocol) $\pi$ and every distribution $\mu$ of the input pair, the [internal information cost](#def-internal-information-cost) is at most the [external information cost](#def-external-information-cost):
>
> $$\mathrm{IC}_\mu(\pi) \le \mathrm{IC}^{\mathrm{ext}}_\mu(\pi).
> \tag{7}$$
>
> The proof is adapted from Braverman and Rao ([2014, sec. 3.2](#ref-braverman2014information)).

> **NOTE:**
>
> *Proof*. Let $c$ be the largest number of bits that $\pi$ sends. Add the bit $0$ to the end of each [transcript](communication-complexity.llms.md#def-transcript) as often as needed to make its length $c$. No transcript is the beginning of a longer one, so different transcripts stay different, and no information cost changes. Let $\Pi_i$ be bit $i$ of the longer transcript, and let $\Pi_{<i}$ be the bits before it. By the [chain rule](https://morrison-lab.github.io/itds/chain-rules.html#thm-mutual-information-chain-rule) theorem for mutual information, used once for each bit,
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X, Y ; \Pi\right)\mathclose{}}
> &= \sum_{i=1}^{c} {\mathbb{I}\mathopen{}\left(X, Y ; \Pi_i \mid \Pi_{<i}\right)\mathclose{}}, \\
> {\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}}
> &= \sum_{i=1}^{c} {\mathbb{I}\mathopen{}\left(X ; \Pi_i \mid Y, \Pi_{<i}\right)\mathclose{}}, \\
> {\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}}
> &= \sum_{i=1}^{c} {\mathbb{I}\mathopen{}\left(Y ; \Pi_i \mid X, \Pi_{<i}\right)\mathclose{}}.
> \end{aligned}
> \tag{8}$$
>
> The chain rule and the inequalities for mutual information also hold given another variable or an event: apply them to the conditional distribution for each value, and average. So it is enough to compare the terms for one $i$ and one value $h$ of $\Pi_{<i}$, and then to average over $h$ and add over $i$. Let $E$ be the event $\Pi_{<i} = h$. We show that
>
> $$\begin{aligned}
> &{\mathbb{I}\mathopen{}\left(X ; \Pi_i \mid Y, E\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(Y ; \Pi_i \mid X, E\right)\mathclose{}} \\
> &\quad \le {\mathbb{I}\mathopen{}\left(X, Y ; \Pi_i \mid E\right)\mathclose{}}.
> \end{aligned}
> \tag{9}$$
>
> - If the [protocol](#def-private-coin-protocol) has stopped, then $\Pi_i$ is an added $0$, and all three terms are $0$.
>
> - If Alice sends $\Pi_i$, then the second term is $0$ by [Lemma 1](#lem-sender-learns-nothing). The chain rule splits the right side, and [mutual information is at least zero](https://morrison-lab.github.io/itds/mutual-information.html#thm-mutual-information-nonnegative):
>
>   $$\begin{aligned}
>   &{\mathbb{I}\mathopen{}\left(X, Y ; \Pi_i \mid E\right)\mathclose{}} \\
>   &\quad = {\mathbb{I}\mathopen{}\left(Y ; \Pi_i \mid E\right)\mathclose{}} + {\mathbb{I}\mathopen{}\left(X ; \Pi_i \mid Y, E\right)\mathclose{}} \\
>   &\quad \ge {\mathbb{I}\mathopen{}\left(X ; \Pi_i \mid Y, E\right)\mathclose{}}.
>   \end{aligned}
>   \tag{10}$$
>
> - If Bob sends $\Pi_i$, the same argument holds with the parties exchanged.

> **NOTE:**
>
> **Example 5 (An observer of the protocol for AND)**  
>
> In [Example 2](#exm-and-information), the inputs fix the [transcript](communication-complexity.llms.md#def-transcript), so what the observer learns is the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy) of the transcript. The transcript $00$ has probability $1/2$, and $10$ and $11$ have probability $1/4$ each:
>
> $$\begin{aligned}
> \mathrm{IC}^{\mathrm{ext}}_\mu(\pi)
> &= \frac{1}{2} \log_2 2 + \frac{1}{4} \log_2 4 + \frac{1}{4} \log_2 4 \\
> &= \frac{1}{2} + \frac{1}{2} + \frac{1}{2} \\
> &= \frac{3}{2}.
> \end{aligned}
> \tag{11}$$
>
> This equals the [internal information cost](#def-internal-information-cost) found there, so the two sides of [Theorem 1](#thm-internal-external-information) can be the same. In [Example 3](#exm-shared-input-information) the two costs are $0$ and $n$, so they can also be far apart.

> **NOTE:**
>
> **Theorem 2 (The external information cost is at most the number of bits sent)** Let $\pi$ be a [private-coin protocol](#def-private-coin-protocol) that never sends more than $c$ bits. For every distribution $\mu$ of the input pair, its [external information cost](#def-external-information-cost) satisfies
>
> $$\mathrm{IC}^{\mathrm{ext}}_\mu(\pi) \le c.
> \tag{12}$$

> **NOTE:**
>
> *Proof*. No [transcript](communication-complexity.llms.md#def-transcript) is the beginning of a longer one, so there are at most $2^c$ transcripts, as in the proof of [the count of transcripts](communication-complexity.llms.md#thm-protocol-rectangles). A random variable with at most $2^c$ values [has entropy at most](https://morrison-lab.github.io/itds/mutual-information.html#thm-entropy-at-most-log-values) $\log_2 2^c$. So
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X, Y ; \Pi\right)\mathclose{}}
> &= {\mathbb{H}\mathopen{}\left(\Pi\right)\mathclose{}} - {\mathbb{H}\mathopen{}\left(\Pi \mid X, Y\right)\mathclose{}} \\
> &\le {\mathbb{H}\mathopen{}\left(\Pi\right)\mathclose{}} \\
> &\le \log_2 2^c \\
> &= c.
> \end{aligned}
> \tag{13}$$

> **NOTE:**
>
> **Example 6 (Testing equality while revealing less than four bits)** Alice and Bob each hold $n$ bits, and all $4^n$ input pairs are equally likely. They compare one position at a time. Alice sends her bit, and Bob sends $1$ if his bit is the same and $0$ if not. They stop at the first difference with output $0$, or after $n$ equal positions with output $1$. The [protocol computes](communication-complexity.llms.md#def-protocol-computes) the [equality function](communication-complexity.llms.md#def-equality-function), and it sends up to $2n$ bits.
>
> Bob knows $y$, so the [transcript](communication-complexity.llms.md#def-transcript) tells him only where the first difference is. The first difference is at position $j$ with probability $2^{-j}$, and there is none with probability $2^{-n}$. So he learns
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}}
> &= \sum_{j=1}^n 2^{-j} \log_2 2^j + 2^{-n} \log_2 2^n \\
> &= \sum_{j=1}^n j 2^{-j} + n 2^{-n} \\
> &= 2 - (n + 2) 2^{-n} + n 2^{-n} \\
> &= 2 - 2^{1-n}
> \end{aligned}
> \tag{14}$$
>
> bits. Alice learns the same amount about $y$. The [internal information cost](#def-internal-information-cost) is
>
> $$\begin{aligned}
> \mathrm{IC}_\mu(\pi)
> &= 2 - 2^{1-n} + 2 - 2^{1-n} \\
> &= 4 - 2^{2-n},
> \end{aligned}
> \tag{15}$$
>
> which is less than $4$ for every $n$. [Figure 1](#fig-equality-information) compares it with the largest number of bits sent.
>
> Show code
>
> ``` downlit
> lengths <- 1:8 # check-unexplained-choices: allow
> costs <- tibble::tibble(
>   n = rep(lengths, times = 2),
>   bits = c(2 * lengths, 4 - 2^(2 - lengths)),
>   cost = rep(
>     c("Largest number of bits sent", "Internal information cost"),
>     each = length(lengths)
>   )
> )
>
> ggplot2::ggplot(
>   costs,
>   ggplot2::aes(x = n, y = bits, color = cost, shape = cost)
> ) +
>   ggplot2::geom_line() +
>   ggplot2::geom_point(size = 2.5) +
>   ggplot2::scale_x_continuous(
>     breaks = lengths # check-unexplained-choices: allow
>   ) +
>   ggplot2::expand_limits(y = 0) +
>   ggplot2::labs(
>     x = "Input length n", y = "Bits", color = NULL, shape = NULL
>   ) +
>   ggplot2::theme_minimal() +
>   ggplot2::theme(legend.position = "bottom")
> ```
>
> [![Two series of points against the input length n from 1 to 8. The largest number of bits sent rises in a straight line from 2 to 16. The internal information cost starts at 2 and levels off just below 4.](information-complexity_files/figure-html/fig-equality-information-1.png)](information-complexity_files/figure-html/fig-equality-information-1.png "Figure 1: Two costs of comparing two random n-bit inputs one position at a time. The largest number of bits sent grows with n, while the internal information cost stays below 4 bits.")
>
> Figure 1: Two costs of comparing two random n-bit inputs one position at a time. The largest number of bits sent grows with n, while the internal information cost stays below 4 bits.

# 4 The information complexity of a function

> **NOTE:**
>
> **Definition 4 (Information complexity)** Let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of Alice’s input and Bob’s input, and let $\mu$ be a distribution of the input pair. The **information complexity** of $f$ under $\mu$ is the greatest lower bound of the [internal information cost](#def-internal-information-cost) over the [private-coin protocols](#def-private-coin-protocol) whose output is always right:
>
> $$\begin{aligned}
> &\mathrm{IC}_\mu(f) = \inf_\pi \mathrm{IC}_\mu(\pi), \\
> &\quad \text{where } \pi(x, y) = f(x, y) \text{ for all } x \text{ and } y
> \end{aligned}
> \tag{16}$$
>
> (adapted from [Braverman and Rao 2014, sec. 6.2](#ref-braverman2014information)). The inputs in the condition include those that have probability $0$ under $\mu$.

> **NOTE:**
>
> **Example 7 (Equality needs many bits in the worst case, but reveals little on average)**  
>
> Let all pairs of $n$-bit inputs be equally likely. By [Example 6](#exm-equality-early-stop), the [information complexity](#def-information-complexity) of the [equality function](communication-complexity.llms.md#def-equality-function) is less than $4$, for every $n$. But its [communication complexity](communication-complexity.llms.md#def-communication-complexity) is $n + 1$.
>
> The two numbers measure different quantities. Communication complexity counts the bits sent on the worst input pair, while information complexity is an average over random pairs. Most random pairs differ in an early position, so the [protocol](#def-private-coin-protocol) of [Example 6](#exm-equality-early-stop) usually stops after a few bits. On the rare pairs where it runs for long, the parties learn a lot about each other’s inputs.

# 5 Many problems at once

> **NOTE:**
>
> **Definition 5 (The k-fold version of a function)** Let $k$ be a positive integer, let $f$ be a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) of Alice’s input and Bob’s input, and let $\mu$ be a distribution of the input pair. The $k$-fold version of $f$ applies $f$ to $k$ separate input pairs:
>
> $$\begin{aligned}
> &f^k\mathopen{}\left((x_1, \dots, x_k), (y_1, \dots, y_k)\right)\mathclose{} \\
> &\quad = \mathopen{}\left(f(x_1, y_1), \dots, f(x_k, y_k)\right)\mathclose{}
> \end{aligned}
> \tag{17}$$
>
> (adapted from [Braverman and Rao 2014, sec. 3.2](#ref-braverman2014information)). The distribution $\mu^k$ draws the $k$ pairs $(x_j, y_j)$ independently, each from $\mu$.

> **NOTE:**
>
> **Example 8 (Two copies of AND)**  
>
> Let $f$ be the AND of two single bits, and let $k = 2$. If Alice holds $(1, 0)$ and Bob holds $(1, 1)$, the value of the [2-fold version](#def-k-fold-version) is
>
> $$f^2\mathopen{}\left((1, 0), (1, 1)\right)\mathclose{} = (1 \land 1, 0 \land 1) = (1, 0).
> \tag{18}$$

> **NOTE:**
>
> **Example 9 (Ten pairs of bits cost less than ten times one pair)**  
>
> One AND of two bits has [communication complexity](communication-complexity.llms.md#def-communication-complexity) $2$, since its value can depend on either bit, so both parties must send something. Now let $f$ be the AND, and let Alice and Bob compute its [10-fold version](#def-k-fold-version).
>
> 1.  Alice sends the number $w$ of $1$s in her ten bits. There are $11$ possible values, so $4$ bits are enough.
> 2.  She sends which of the $\binom{10}{w}$ strings with $w$ ones she holds.
> 3.  Bob sends his bits at the $w$ positions where she holds a $1$. The answers at the other positions are $0$, so they need no bits.
>
> [Table 1](#tbl-and-ten-pairs) counts the bits of steps 2 and 3.
>
> | $w$  | Strings with $w$ ones | Bits in step 2 | Bits in step 3 | Steps 2 and 3 |
> |:----:|:---------------------:|:--------------:|:--------------:|:-------------:|
> | $0$  |          $1$          |      $0$       |      $0$       |      $0$      |
> | $1$  |         $10$          |      $4$       |      $1$       |      $5$      |
> | $2$  |         $45$          |      $6$       |      $2$       |      $8$      |
> | $3$  |         $120$         |      $7$       |      $3$       |     $10$      |
> | $4$  |         $210$         |      $8$       |      $4$       |     $12$      |
> | $5$  |         $252$         |      $8$       |      $5$       |     $13$      |
> | $6$  |         $210$         |      $8$       |      $6$       |     $14$      |
> | $7$  |         $120$         |      $7$       |      $7$       |     $14$      |
> | $8$  |         $45$          |      $6$       |      $8$       |     $14$      |
> | $9$  |         $10$          |      $4$       |      $9$       |     $13$      |
> | $10$ |          $1$          |      $0$       |      $10$      |     $10$      |
>
> Table 1: The bits sent after the count, for each number of ones that Alice may hold.
>
> The largest total is $4 + 14 = 18$ bits, which is less than $10 \cdot 2 = 20$. So the number of bits for many problems can be smaller than the sum over the problems.

> **NOTE:**
>
> **Theorem 3 (The information complexity of the k-fold version is k times the information complexity)** For every positive integer $k$, function $f$, and distribution $\mu$ of its input pair, the [information complexity](#def-information-complexity) of the $k$-fold version is
>
> $$\mathrm{IC}_{\mu^k}(f^k) = k \, \mathrm{IC}_\mu(f)
> \tag{19}$$
>
> (adapted from [Braverman and Rao 2014, sec. 3.2](#ref-braverman2014information)).

> **NOTE:**
>
> *Proof*. **At most.** Let $\pi$ be a [private-coin protocol](#def-private-coin-protocol) whose output is always $f(x, y)$. Run it on each of the $k$ pairs in turn, with new coins each time. The $k$ runs are independent, so the information that each party learns is the sum over the runs. The [internal information cost](#def-internal-information-cost) is $k \, \mathrm{IC}_\mu(\pi)$. Taking the greatest lower bound over $\pi$ gives
>
> $$\mathrm{IC}_{\mu^k}(f^k) \le k \, \mathrm{IC}_\mu(f).
> \tag{20}$$
>
> **At least.** Let $\pi$ be a private-coin protocol whose output is always $f^k(x, y)$. We build a [protocol](#def-private-coin-protocol) $\tau$ for one copy that uses $\pi$. Let $(U, V)$ be its input pair, drawn from $\mu$.
>
> 1.  Alice draws $J$ from ${\mathopen{}\left\{1, \dots, k\right\}\mathclose{}}$, with all values equally likely. She draws $X_1, \dots, X_{J-1}$ and $Y_{J+1}, \dots, Y_k$ from their distributions under $\mu$, and sends $J$ and all these values to Bob, each written with a fixed number of bits.
> 2.  Alice draws each of $X_{J+1}, \dots, X_k$ from its distribution given the $Y$ at the same position, and keeps them to herself. Bob draws each of $Y_1, \dots, Y_{J-1}$ from its distribution given the $X$ at the same position, and keeps them to himself.
> 3.  They set $X_J = U$ and $Y_J = V$, and run $\pi$ on $X = (X_1, \dots, X_k)$ and $Y = (Y_1, \dots, Y_k)$. The output of $\tau$ is entry $J$ of the output of $\pi$.
>
> Bob’s draws in step 2 depend on what Alice sends, but his random variable can hold one draw in advance for every value that she might send. So $\tau$ is a private-coin protocol. The output of $\tau$ is always $f(U, V)$. Whatever $J$ is, the pair $(X, Y)$ has distribution $\mu^k$.
>
> Let $\Pi$ be the [transcript](communication-complexity.llms.md#def-transcript) of $\pi$, let $X_{<j}$ denote the entries of $X$ before position $j$, and let $Y_{>j}$ denote the entries of $Y$ after it. The values sent in step 1 are independent of $(U, V)$, so they tell Alice nothing about $V$. By the [chain rule](https://morrison-lab.github.io/itds/chain-rules.html#thm-mutual-information-chain-rule), what Alice learns in $\tau$ is
>
> $$\begin{aligned}
> &{\mathbb{I}\mathopen{}\left(V ; J, X_{<J}, Y_{>J}, \Pi \mid U\right)\mathclose{}} \\
> &\quad = {\mathbb{I}\mathopen{}\left(V ; J, X_{<J}, Y_{>J} \mid U\right)\mathclose{}} \\
> &\qquad + {\mathbb{I}\mathopen{}\left(V ; \Pi \mid U, J, X_{<J}, Y_{>J}\right)\mathclose{}} \\
> &\quad = {\mathbb{I}\mathopen{}\left(V ; \Pi \mid U, J, X_{<J}, Y_{>J}\right)\mathclose{}} \\
> &\quad = \frac{1}{k}\sum_{j=1}^{k} {\mathbb{I}\mathopen{}\left(Y_j ; \Pi \mid X_j, X_{<j}, Y_{>j}\right)\mathclose{}}.
> \end{aligned}
> \tag{21}$$
>
> Given $X_j$, the entry $Y_j$ is independent of all entries at the other positions. Also, adding $X_{>j}$ cannot lower the information, by the chain rule and because conditional mutual information [is at least zero](https://morrison-lab.github.io/itds/chain-rules.html#thm-conditional-mutual-information-nonnegative). So each term of the sum satisfies
>
> $$\begin{aligned}
> &{\mathbb{I}\mathopen{}\left(Y_j ; \Pi \mid X_j, X_{<j}, Y_{>j}\right)\mathclose{}} \\
> &\quad \le {\mathbb{I}\mathopen{}\left(Y_j ; X_{>j}, \Pi \mid X_j, X_{<j}, Y_{>j}\right)\mathclose{}} \\
> &\quad = {\mathbb{I}\mathopen{}\left(Y_j ; X_{>j} \mid X_j, X_{<j}, Y_{>j}\right)\mathclose{}} \\
> &\qquad + {\mathbb{I}\mathopen{}\left(Y_j ; \Pi \mid X, Y_{>j}\right)\mathclose{}} \\
> &\quad = {\mathbb{I}\mathopen{}\left(Y_j ; \Pi \mid X, Y_{>j}\right)\mathclose{}}.
> \end{aligned}
> \tag{22}$$
>
> By the chain rule, taking the positions from $k$ down to $1$,
>
> $$\sum_{j=1}^{k} {\mathbb{I}\mathopen{}\left(Y_j ; \Pi \mid X, Y_{>j}\right)\mathclose{}} = {\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}}.
> \tag{23}$$
>
> So Alice learns at most ${\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}} / k$ in $\tau$. The same argument, with the parties exchanged and the positions taken from $1$ up to $k$, shows that Bob learns at most ${\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}} / k$. Adding the two bounds gives
>
> $$\begin{aligned}
> \mathrm{IC}_\mu(f)
> &\le \mathrm{IC}_\mu(\tau) \\
> &\le \frac{1}{k} \mathrm{IC}_{\mu^k}(\pi).
> \end{aligned}
> \tag{24}$$
>
> Taking the greatest lower bound over $\pi$ gives $k \, \mathrm{IC}_\mu(f) \le \mathrm{IC}_{\mu^k}(f^k)$.

> **NOTE:**
>
> **Example 10 (Comparing a thousand pairs of files)**  
>
> Alice and Bob compare $k = 1000$ independent pairs of files of $n$ bits, with all pairs of files equally likely. One comparison has [information complexity](#def-information-complexity) less than $4$, by [Example 7](#exm-information-complexity-equality). By [Theorem 3](#thm-information-copies), the thousand comparisons together have information complexity less than $4000$, however long the files are.

> **NOTE:**
>
> **Corollary 1 (The number of bits sent for the k-fold version is at least k times the information complexity)** Let $\pi$ be a [private-coin protocol](#def-private-coin-protocol) whose output is always the value of the $k$-fold version of $f$, and let $c$ be the largest number of bits that it sends. For every distribution $\mu$ of one input pair, the [information complexity](#def-information-complexity) of $f$ gives the bound
>
> $$c \ge k \, \mathrm{IC}_\mu(f)
> \tag{25}$$
>
> (adapted from [Braverman and Rao 2014, sec. 3.2](#ref-braverman2014information)).

> **NOTE:**
>
> *Proof*. By [Theorem 2](#thm-external-information-communication), [Theorem 1](#thm-internal-external-information), [Definition 4](#def-information-complexity), and [Theorem 3](#thm-information-copies), in that order,
>
> $$\begin{aligned}
> c
> &\ge \mathrm{IC}^{\mathrm{ext}}_{\mu^k}(\pi) \\
> &\ge \mathrm{IC}_{\mu^k}(\pi) \\
> &\ge \mathrm{IC}_{\mu^k}(f^k) \\
> &= k \, \mathrm{IC}_\mu(f).
> \end{aligned}
> \tag{26}$$

> **NOTE:**
>
> **Example 11 (Comparing single bits has no shortcut in bulk)**  
>
> Let $f(x, y)$ be $1$ if the single bits $x$ and $y$ differ, and $0$ if not, with the four input pairs equally likely. Take any [protocol](#def-private-coin-protocol) whose output is always $f(x, y)$. The [transcript](communication-complexity.llms.md#def-transcript) gives the output, and the output together with $y$ gives $x$. So Bob always learns Alice’s bit, which was a fair coin to him, and Alice always learns Bob’s bit in the same way:
>
> $${\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}} = 1
> \quad \text{and} \quad
> {\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}} = 1.
> \tag{27}$$
>
> So the [information complexity](#def-information-complexity) of $f$ is $2$.
>
> By [Corollary 1](#cor-communication-copies), a protocol for the $k$-fold version sends at least $2k$ bits on some input. If Alice and Bob send each other all their bits, they send exactly $2k$. So solving many of these problems together does not save even one bit.

> **NOTE:**
>
> *Remark 1* (Information complexity as an average number of bits). [Corollary 1](#cor-communication-copies) bounds the bits sent per input pair from below by the [information complexity](#def-information-complexity). A matching result holds for [protocols](#def-private-coin-protocol) that may err. Let $\rho$ be a number in $(0, 1)$, and let $\mathrm{IC}_\mu(f, \rho)$ denote the greatest lower bound of the [internal information cost](#def-internal-information-cost) over the protocols whose output is wrong with probability at most $\rho$, for an input pair drawn from $\mu$. Allow the same probability of error for each of many independent pairs. As the number of pairs grows, the smallest number of bits per pair approaches $\mathrm{IC}_\mu(f, \rho)$ ([Braverman and Rao 2014, sec. 6.2](#ref-braverman2014information)). This limit is a counterpart for conversations of a result about [compression](kolmogorov-complexity.llms.md): the best average length per symbol approaches the [entropy](https://morrison-lab.github.io/pds/entropy.html#def-entropy).

> **NOTE:**
>
> *Remark 2* (Lower bounds for protocols that may err). The idea of [Theorem 3](#thm-information-copies) also gives lower bounds for [protocols](#def-private-coin-protocol) that may err. Two sets have an element in common exactly when the AND of their two membership bits is $1$ for some element. Bar-Yossef et al. ([2004](#ref-baryossef2004information)) use this fact to prove that a protocol for [disjointness](communication-complexity.llms.md#rem-disjointness-randomized) with a small error must reveal at least a fixed amount of information for each element, when the sets are drawn from a suitable distribution. So the number of bits sent grows at least in proportion to the number of elements. Braverman and Garg ([2011](#ref-braverman2011lecture)) give a short version of the proof, where the two membership bits of each element have the distribution of [Exercise 1](#exr-and-information).

# 6 Exercises

> **NOTE:**
>
> **Exercise 1 (The protocol for AND when the two bits are never both 1)** In the [protocol](#def-private-coin-protocol) of [Example 2](#exm-and-information), Alice sends $x$ and Bob replies with $x \land y$. Now let the input pairs $(0, 0)$, $(0, 1)$ and $(1, 0)$ have probability $1/3$ each.
>
> Find the [internal information cost](#def-internal-information-cost) of this protocol.

> **NOTE:**
>
> *Solution 1*. First, what Bob learns about $X$. The [transcript](communication-complexity.llms.md#def-transcript) includes $X$, so he learns the [entropy](https://morrison-lab.github.io/itds/entropy.html#def-conditional-entropy) of $X$ given $Y$.
>
> - If $Y = 1$, which has probability $1/3$, then $X = 0$ for certain, and he learns nothing.
> - If $Y = 0$, which has probability $2/3$, then $X$ is $0$ or $1$ with probability $1/2$ each, and he learns one bit.
>
> So
>
> $$\begin{aligned}
> {\mathbb{I}\mathopen{}\left(X ; \Pi \mid Y\right)\mathclose{}}
> &= \frac{1}{3} \cdot 0 + \frac{2}{3} \cdot 1 \\
> &= \frac{2}{3}.
> \end{aligned}
> \tag{28}$$
>
> Next, what Alice learns about $Y$. The two bits are never both $1$, so Bob’s reply is always $0$. She learns nothing:
>
> $${\mathbb{I}\mathopen{}\left(Y ; \Pi \mid X\right)\mathclose{}} = 0.
> \tag{29}$$
>
> The [internal information cost](#def-internal-information-cost) is the sum:
>
> $$\begin{aligned}
> \mathrm{IC}_\mu(\pi)
> &= \frac{2}{3} + 0 \\
> &= \frac{2}{3}.
> \end{aligned}
> \tag{30}$$
>
> It is less than the $3/2$ of [Example 2](#exm-and-information), where the two bits were independent.

# Further reading

> **NOTE:**
>
> - Braverman and Rao ([2014](#ref-braverman2014information)): the [internal information cost](information-complexity.llms.md#def-internal-information-cost), the $k$-fold version of a function, and why [information complexity](information-complexity.llms.md#def-information-complexity) is an average number of bits. A free draft is on [arXiv, whose section numbers are the ones cited here](https://arxiv.org/abs/1106.3595).
> - Braverman and Garg ([2011](#ref-braverman2011lecture)): a short proof of the lower bound for disjointness, and [protocols](information-complexity.llms.md#def-private-coin-protocol) that compress a conversation.

# References

Bar-Yossef, Ziv, T. S. Jayram, Ravi Kumar, and D. Sivakumar. 2004. “An Information Statistics Approach to Data Stream and Communication Complexity.” *Journal of Computer and System Sciences* 68 (4): 702–32. <https://doi.org/10.1016/j.jcss.2003.11.006>.

Braverman, Mark, and Ankit Garg. 2011. *Lectures 17 and 18, COS 597D: Information Theory in Computer Science*. Princeton University lecture notes. <https://www.cs.princeton.edu/courses/archive/fall11/cos597D/L17.pdf>.

Braverman, Mark, and Anup Rao. 2014. “Information Equals Amortized Communication.” *IEEE Transactions on Information Theory* 60 (10): 6058–69. <https://doi.org/10.1109/TIT.2014.2347282>.

Back to top
