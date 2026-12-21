---
title: "Fair Game with an Unfair Coin"
description: "A coin that might be biased, and a game that must not be."
date: 2026-12-23
time: 5            # 5, 15 or 60 (minutes)
no_paper: true     # doable in your head
tags: [Light brain teaser]
source: "A quant interview"
---

You have a coin that might be unfair: you do not know the probability that it lands on heads or tails.

Using only this coin, how can you design a game between two players in which each player has exactly the same chance of winning?

<!-- solution -->

The idea is **rejection sampling**: toss the coin twice.

- **HT**: player 1 wins.
- **TH**: player 2 wins.
- **HH** or **TT**: forget these two tosses and start again from zero.

Why it is fair: call $p$ the probability of tails. The two tosses are independent, so

$$P(HT) = (1 - p)\,p = p\,(1 - p) = P(TH).$$

Whatever $p$ is, the two winning outcomes have exactly the same probability. Throwing away HH and TT does not change that: given that the game ends, each player wins with probability $1/2$. (This works as long as the coin can land on both sides, that is $0 < p < 1$.)

{% include puzzles/unfair-coin-square.svg %}

<!-- follow-up -->

How many times do you have to toss the coin, on average, before the game ends? How can you interpret it?

<!-- follow-up-solution -->

Each round of two tosses ends the game unless it gives HH or TT, which happens with probability

$$P(HH \text{ or } TT) = p^2 + (1 - p)^2.$$

So a round ends the game with probability

$$q = 1 - p^2 - (1 - p)^2 = 2p(1 - p).$$

If $N$ is the number of tosses, the number of rounds $N/2$ follows a geometric distribution with parameter $q$, so its expectation is $1/q$:

$$E[N] = 2 \cdot \frac{1}{2p(1 - p)} = \frac{1}{p(1 - p)}.$$

It is smallest for a fair coin, $p = 1/2$, where $E[N] = 4$. The further the coin is from fair, the longer the game: with $p = 0.1$, it takes about 11 tosses on average.

**Interpretation:** you trade tosses for fairness. The game is always perfectly fair, and the more biased the coin, the more tosses you have to throw away to get there.

{% include puzzles/unfair-coin-tosses.svg %}
