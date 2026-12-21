---
title: "Sharpe Ratio of 1"
description: "How often does a strategy with a Sharpe ratio of 1 make money?"
date: 2026-12-24
time: 5            # 5, 15 or 60 (minutes)
tags: [Finance]
source: "A quant interview"
---

A strategy has a Sharpe ratio of 1 over a given period. Assume its return over that period is normally distributed.

What is the probability that its return over the period is **non-negative**?

<!-- hint -->

The Sharpe ratio is defined as $\mu / \sigma$, where $\mu$ is the average return and $\sigma$ its standard deviation (ignoring the risk-free rate).

<!-- solution -->

Call $R$ the return, with mean $\mu$ and standard deviation $\sigma$, so that $\mu / \sigma = 1$. Standardize it:

$$P(R \geq 0) = P\left(\frac{R - \mu}{\sigma} \geq -\frac{\mu}{\sigma}\right) = P(X \geq -1),$$

where $X$ follows a standard normal distribution.

In other words, a Sharpe ratio of 1 means that **0 is exactly one standard deviation below the mean**. With a drawing, the answer follows from the one number to remember about the normal distribution: about **68%** of the mass lies within one standard deviation of the mean.

- The remaining 32% is split equally between the two tails: 16% on each side.
- $R \geq 0$ is everything except the left tail: $68\% + 16\% = 84\%$.

So $P(R \geq 0) = P(X \geq -1) \approx 84\%$ (more precisely 84.1%).

{% include puzzles/sharpe-ratio.svg %}
