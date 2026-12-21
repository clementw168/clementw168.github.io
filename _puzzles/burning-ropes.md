---
title: "Burning Ropes"
description: "Two ropes, a lighter, and exactly 45 minutes to measure."
date: 2026-12-21
time: 5            # 5, 15 or 60 (minutes)
no_paper: true     # doable in your head
tags: [Light brain teaser]
source: "A Practical Guide to Quantitative Finance Interviews (Xinfeng Zhou)"
---

You have two ropes and a lighter. Each rope takes exactly one hour to burn from one end to the other.

But the ropes are not uniform: some parts are denser and burn more slowly than others, and the two ropes are not alike. So marking the middle of a rope does not tell you when 30 minutes have passed.

How can you measure **exactly 45 minutes**?

{% include puzzles/burning-ropes-problem.svg %}

<!-- hint -->

What durations can you measure with a single rope?

<!-- hint -->

What happens if you light a rope at both ends?

<!-- solution -->

Start with what a single rope can measure:

- **Lit at one end**, it burns in 60 minutes.
- **Lit at both ends**, it burns in exactly 30 minutes, whatever its density. Every part of the rope is burned by one of the two flames, and the two flames burn at the same time, so together they get through one hour's worth of rope in half an hour. The flames meet wherever that half hour runs out, which is not necessarily in the middle.

Now combine the two ropes:

1. At time 0, light **rope 1 at both ends** and **rope 2 at one end**.
2. Rope 1 burns out after exactly **30 minutes**. At that moment, rope 2 has burned for 30 minutes, so exactly 30 minutes' worth of rope 2 is left (not necessarily half its length).
3. Right then, **light the other end of rope 2**. Burning from both ends, its remaining 30 minutes' worth takes **15 minutes**.
4. Rope 2 burns out at 30 + 15 = **45 minutes**.

{% include puzzles/burning-ropes-solution.svg %}
