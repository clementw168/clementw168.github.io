---
title: "Tigers and Sheep"
description: "2048 hungry but very careful tigers, and one sheep. What happens?"
date: 2026-12-18
time: 5            # 5, 15 or 60 (minutes)
no_paper: true     # doable in your head
tags: [Light brain teaser]
source: "A Practical Guide to Quantitative Finance Interviews (Xinfeng Zhou)"
---

We are in a magical field with tigers and sheep. Tigers want to eat sheep, but they absolutely do not want to die. If a tiger eats a sheep, it turns into a sheep itself (and can then be eaten by another tiger).

What happens in the long run if there are **2048 tigers and 1 sheep** in the field? Assume that all the tigers are perfectly logical.

<!-- hint -->

Start with small examples.

<!-- solution -->

In problems like this, it is easier to start with small cases.

- **1 tiger, 1 sheep.** The tiger eats the sheep and becomes a sheep. There is no tiger left to eat it, so it is safe.
- **2 tigers, 1 sheep.** If one tiger eats the sheep, we get 1 tiger and 1 sheep, so the new sheep gets eaten (case above). So no tiger eats: the sheep survives.
- **3 tigers, 1 sheep.** If one tiger eats the sheep, we get 2 tigers and 1 sheep, and we just saw that in that configuration the sheep survives. So a tiger can safely eat.
- And so on.

By induction, with $n$ tigers the sheep gets eaten if $n$ is odd and survives if $n$ is even.

With $n = 2048$ tigers, which is even, **nothing happens**: no tiger dares to eat the sheep, and the field stays as it is forever.