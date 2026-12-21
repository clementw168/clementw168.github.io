---
title: "Two Piles of Stones"
description: "Wythoff's game: finding a winning strategy makes the golden ratio appear"
date: 2026-12-25
time: 60           # 5, 15 or 60 (minutes)
tags: [Light brain teaser]
---

There are two piles of stones, with **2026** and **3141** stones. Two players take turns. On each move, a player may either:

1. remove any positive number of stones from **one** pile, or
2. remove the **same** positive number of stones from **both** piles.

The player who takes the last stone wins.

Is the starting position winning or losing for the first player? If it is winning:

1. find a winning first move;
2. explain why that move leaves your opponent in a losing position;
3. bonus: characterize all losing positions.

<!-- hint -->

Start with small numbers first.

<!-- solution -->

Call a position **losing** if the player about to move loses against perfect play, and **winning** otherwise. A position is losing exactly when every move from it leads to a winning position, and winning when at least one move leads to a losing position. The empty position $(0, 0)$ is losing: the previous player just took the last stone.

### Small cases

Write positions as $(x, y)$ with $x \le y$ (the order of the piles does not matter).

- $(0, y)$ with $y > 0$: take the whole pile. **Winning.**
- $(1, 1)$: take one stone from both piles. **Winning.**
- $(1, 2)$: every move leads to $(0, 2)$, $(1, 1)$, $(1, 0)$ or $(0, 1)$, all winning. **Losing.**
- $(1, y)$ with $y \geq 3$, $(2, 2)$, $(2, 3)$, $(2, y)$...: one move reaches $(1, 2)$. **Winning.**
- $(3, 4)$: remove 2 from both piles to reach $(1, 2)$. **Winning.**
- $(3, 5)$: no move reaches $(0, 0)$ or $(1, 2)$. **Losing.**

Going on like this gives the first losing positions:

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| $a_n$ | 0 | 1 | 3 | 4 | 6 | 8 | 9 | 11 | 12 |
| $b_n$ | 0 | 2 | 5 | 7 | 10 | 13 | 15 | 18 | 20 |

Two patterns stand out:

1. **Every number appears exactly once** in the table: $a_n$ is always the smallest number not used yet.
2. **The differences are $0, 1, 2, 3, \dots$**: $b_n = a_n + n$.

### Why these are exactly the losing positions

Build the pairs this way: $a_n$ is the smallest number not used in an earlier pair, and $b_n = a_n + n$. Then:

- **No move goes from one pair to another.** A move on one pile keeps the other pile, but every number appears in only one pair. A move on both piles keeps the difference, but every difference appears in only one pair.
- **From any other position $(x, y)$, $x \le y$, some move reaches a pair.** The number $x$ appears exactly once in the table.
  - If $x = b_n$: take stones from pile $y$ down to $a_n$ (possible, since $a_n < b_n = x \le y$). You reach $(b_n, a_n)$.
  - If $x = a_n$, look at the difference $d = y - x$. If $d > n$, take stones from pile $y$ down to $b_n$. If $d < n$, the pair $(a_d, b_d)$ has $a_d < a_n = x$: remove $x - a_d$ stones from both piles to reach it. ($d = n$ is the pair itself.)

So whoever moves to one of these pairs can always answer the opponent's move with another pair, until reaching $(0, 0)$ and winning. These pairs are exactly the losing positions.

### The golden ratio

The pairs have a closed form. With the golden ratio $\varphi = \frac{1 + \sqrt 5}{2} \approx 1.618$:

$$a_n = \lfloor n \varphi \rfloor, \qquad b_n = \lfloor n \varphi^2 \rfloor = a_n + n.$$

The second equality comes from $\varphi^2 = \varphi + 1$. Two facts make this work:

- **The two sequences use every positive integer exactly once.** This is Beatty's theorem: if $\alpha, \beta > 1$ are irrational with $\frac{1}{\alpha} + \frac{1}{\beta} = 1$, then $\lfloor n\alpha \rfloor$ and $\lfloor n\beta \rfloor$ ($n \geq 1$) together hit every positive integer exactly once. Here $\frac{1}{\varphi} + \frac{1}{\varphi^2} = \frac{\varphi + 1}{\varphi^2} = 1$.

  *Proof:* $\lfloor n\alpha \rfloor < N$ exactly when $n < N / \alpha$, so $\lfloor N/\alpha \rfloor$ terms of the first sequence are below $N$, and $\lfloor N/\beta \rfloor$ of the second. Since $N/\alpha + N/\beta = N$ and both are not integers, $\lfloor N/\alpha \rfloor + \lfloor N/\beta \rfloor = N - 1$. So for every $N$, exactly $N - 1$ terms lie in $\{1, \dots, N - 1\}$: each new integer is hit exactly once.
- **These are the same pairs as the table.** Both have increasing $a_n$, $b_n = a_n + n$, and every number used once. That forces $a_n$ to be the smallest unused number $u$. Indeed $u$ appears in some later pair $m \geq n$. If $u = b_m$, then $a_m < u$ is a smaller unused number. If $u = a_m$ with $m > n$, then $a_n < a_m = u$ is. Both are impossible, so $u = a_n$.

{% include puzzles/two-piles-board.svg %}

### The position (2026, 3141)

The difference is $3141 - 2026 = 1115$, and $\lfloor 1115\,\varphi \rfloor = \lfloor 1804.11 \rfloor = 1804 \neq 2026$. So $(2026, 3141)$ is not a losing position: **the first player wins**.

There are three winning first moves, one for each kind of move:

| Move | New position | Losing pair |
|---|---|---|
| Remove **222** from both piles | $(1804, 2919)$ | $n = 1115$: $\lfloor 1115\,\varphi \rfloor = 1804$ |
| Remove **1889** from the pile of 3141 | $(2026, 1252)$ | $n = 774$: $\lfloor 774\,\varphi \rfloor = 1252$ |
| Remove **85** from the pile of 2026 | $(1941, 3141)$ | $n = 1200$: $\lfloor 1200\,\varphi \rfloor = 1941$ |

Each one leaves the opponent in a losing pair. Whatever they do next, the argument above gives a move back to a losing pair, and so on until you take the last stone.

This game is known as **Wythoff's game** (1907).

<!-- thoughts -->

I find this one nearly impossible to solve alone. Starting with small numbers, you quickly see that there seems to be exactly one losing pair for each number.

I first thought the losing positions were something like $(n, 2n - 1)$. But the real answer is much stronger: the golden ratio is hiding behind a game with two piles of stones.
