---
title: "An Autoregressive Signal"
description: "A signal fed by its own past and by noise. When does it converge?"
date: 2026-12-27
time: 15           # 5, 15 or 60 (minutes)
tags: [Finance]
source: "A quant interview"
---

We study an autoregressive signal:

$$x_{n+1} = \alpha\, x_n + \varepsilon_n.$$

The starting value $x_0 > 0$ is fixed. The $\varepsilon_n$ are i.i.d. noise with mean $\mu$ and variance $\sigma^2 > 0$.

When does the signal converge?

<!-- hint -->

Write $x_n$ as a function of $x_0$ and $\varepsilon_0, \dots, \varepsilon_{n-1}$. Then compute its expectation and its variance.

<!-- solution -->

### The formula for $x_n$

Apply the recursion a few times:

$$x_1 = \alpha x_0 + \varepsilon_0, \qquad x_2 = \alpha^2 x_0 + \alpha \varepsilon_0 + \varepsilon_1, \qquad \dots$$

$$x_n = \alpha^n x_0 + \sum_{k=0}^{n-1} \alpha^{n-1-k}\, \varepsilon_k.$$

At each step, everything is multiplied by $\alpha$ and a new noise is added. The first noise $\varepsilon_0$ ends up multiplied by $\alpha^{n-1}$. The last one, $\varepsilon_{n-1}$, is not multiplied at all.

### Expectation and variance

The expectation is linear. With $\sum_{j=0}^{n-1} \alpha^j = \frac{1 - \alpha^n}{1 - \alpha}$, we get:

$$\mathbb{E}[x_n] = \alpha^n x_0 + \mu\, \frac{1 - \alpha^n}{1 - \alpha} \qquad (\alpha \neq 1),$$

$$\mathbb{E}[x_n] = x_0 + n\mu \qquad (\alpha = 1).$$

The noises are independent, so their variances add up. Each one is multiplied by the square of its coefficient:

$$\operatorname{Var}(x_n) = \sigma^2 \sum_{j=0}^{n-1} \alpha^{2j} = \sigma^2\, \frac{1 - \alpha^{2n}}{1 - \alpha^2} \qquad (\lvert\alpha\rvert \neq 1),$$

$$\operatorname{Var}(x_n) = n\sigma^2 \qquad (\lvert\alpha\rvert = 1).$$

### The signal never converges to a value

This is true for every $\alpha$. Suppose $x_n$ converges to some $L$. Then $\varepsilon_n = x_{n+1} - \alpha x_n$ converges to $(1 - \alpha)L$, so $\varepsilon_{n+1} - \varepsilon_n$ goes to 0. But $\varepsilon_{n+1} - \varepsilon_n$ has the same distribution for every $n$, with variance $2\sigma^2 > 0$. So it cannot go to 0.

The reason is simple: a new noise is added at every step. The signal never stops moving.

So we need to ask a different question. Does the **distribution** of $x_n$ converge?

### When $\lvert\alpha\rvert < 1$, the distribution converges

The $\varepsilon_k$ are i.i.d., so we can number them in reverse order without changing the distribution of the sum. So $x_n$ has the same distribution as

$$\alpha^n x_0 + \sum_{j=0}^{n-1} \alpha^j \varepsilon_j.$$

This is the same distribution, but not the same value. That is why the distribution can converge while the signal does not. When $\lvert\alpha\rvert < 1$:

- $\alpha^n x_0$ goes to 0, so the starting value is forgotten;
- the sum converges, because its terms get smaller and smaller, like $\alpha^j$.

So the distribution of $x_n$ converges to the distribution of $\sum_{j \geq 0} \alpha^j \varepsilon_j$. Its mean and variance are

$$\text{mean } \frac{\mu}{1 - \alpha}, \qquad \text{variance } \frac{\sigma^2}{1 - \alpha^2}.$$

These are also the limits of the formulas above. If the noise is Gaussian, the limit is the normal distribution with this mean and this variance.

There is a faster way to find these values. If the distribution has a limit, $x_{n+1}$ and $x_n$ end up with the same distribution. Take the mean and the variance of the recursion: $m = \alpha m + \mu$ and $v = \alpha^2 v + \sigma^2$. So $v = \frac{\sigma^2}{1 - \alpha^2}$. A variance is positive, so we need $\lvert\alpha\rvert < 1$.

### When $\lvert\alpha\rvert \geq 1$, the distribution does not converge

The variance keeps growing. It is $n\sigma^2$ when $\lvert\alpha\rvert = 1$. For $\alpha = 1$, this is a random walk. When $\lvert\alpha\rvert > 1$, it grows like $\alpha^{2n}$. The distribution spreads out more and more, so it cannot converge.

For example, with Gaussian noise, $x_n$ is Gaussian with a variance $v_n$ that goes to infinity. For any bound $K$, $P(\lvert x_n\rvert \leq K) \leq \frac{2K}{\sqrt{2\pi v_n}}$, which goes to 0. This is also true for any noise, but the proof is harder.

{% include puzzles/ar-signal-paths.svg %}

### Answer

The signal never converges to a value. Its distribution converges if and only if $\lvert\alpha\rvert < 1$. The limit has mean $\frac{\mu}{1 - \alpha}$ and variance $\frac{\sigma^2}{1 - \alpha^2}$.

### In finance

- When $\lvert\alpha\rvert < 1$, the signal is **mean-reverting**. A shock shrinks like $\alpha^n$. It takes $\frac{\ln 2}{\ln(1/\lvert\alpha\rvert)}$ steps to lose half of its size: about 6.6 steps for $\alpha = 0.9$. This is the discrete version of the Ornstein–Uhlenbeck process. It is a common model for spreads, rates and volatility.
- When $\alpha = 1$, the signal is a random walk. This is the classic model for log-prices. There is no level to go back to.
- When $\alpha$ gets close to 1, the long-run variance $\frac{\sigma^2}{1 - \alpha^2}$ becomes very large. On real data, it is hard to tell $\alpha = 0.98$ from $\alpha = 1$. Unit-root tests, like the Dickey–Fuller test, are made for this.

