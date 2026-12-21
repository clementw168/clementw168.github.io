---
title: "The Endless Corridor"
description: "A circular corridor of identical doors. How many are there?"
date: 2026-12-22
time: 15           # 5, 15 or 60 (minutes)
no_paper: true     # doable in your head
tags: [Light brain teaser]
source: "A quant interview"
---

You are in a circular corridor that seems endless: it loops back on itself, but nothing tells you when you have gone all the way around. Along the corridor there are many doors, all identical.

Behind each door is a room with a lamp, which is either on or off. The initial state of each lamp is random. When you enter a room, you can switch its lamp on or off. When you leave, you must close the door behind you, so from the corridor you cannot tell which doors you have already opened.

How can you count the number of doors **exactly**?

{% include puzzles/endless-corridor-problem.svg %}

<!-- hint -->

You can walk in both directions.

<!-- solution -->

Call the room you start from S.

1. **Switch S's lamp on.** Then walk forward and open the next doors one by one, switching every lamp **off**, until you find a room whose lamp is **on**. Say it is the $n$-th room after S.
2. This lit room is either S itself (you have come full circle) or a room whose lamp happened to be on. To find out, **switch it off**, then **walk back** $n$ rooms, to S.
3. **Check S's lamp:**
   - If it is still **on**, the lit room was not S. Walk forward again (all the lamps on the way are now off) and continue the search from step 1.
   - If it is **off**, the room you switched off was S itself. You went around exactly once: **there are $n$ doors**.

Why it works: S is the only room you switch on, and every other room you open gets switched off. So when you walk back, S's lamp is off only if you switched it off yourself, that is, if the lit room was S.

{% include puzzles/endless-corridor-solution.svg %}

<!-- thoughts -->

I got this one in a quant interview and did not have time to find the answer.

My idea was probabilistic: mark the start with a code. For example, switch off the lamps of 8 consecutive rooms, which encodes the start as `00000000`. Then walk forward reading the lamps, and stop when you see 8 lamps off in a row again. If the lamps really are random, a given stretch of 8 rooms matches the code by chance with probability $2^{-8} = 1/256$.

It gives an answer that is very likely right, and a longer code makes it even more likely. But it is never certain, and the question asked for an exact count.

<!-- follow-up -->

With the strategy above, how many rooms do you walk past in the worst case, if there are $n$ doors? Can you do better?

<!-- follow-up-solution -->

**The worst case is about $n^2$.** Every false alarm at the $k$-th room costs a round trip of $2k$ rooms: walk back to S, then forward again. In the worst case every room is lit at the start, so there is a false alarm at every $k$ from $1$ to $n - 1$:

$$2 \cdot (1 + 2 + \dots + (n - 1)) + 2n = n^2 + n.$$

**Doubling brings it down to a multiple of $n$.** Work in rounds with a distance $L = 1, 2, 4, 8, \dots$:

1. Switch S on, walk forward $L$ rooms switching every lamp off, then walk back $L$ rooms. You are at S again, whether or not you went around.
2. If S is still on, you did not go all the way around: double $L$ and repeat.
3. If S is off, you went all the way around, and every lamp is now off. Switch S on and walk forward until you find a lit room: it is S, and the number of rooms walked is exactly $n$.

How far do you walk? Each round of distance $L$ costs $2L$ rooms ($L$ forward, $L$ back). If the last round has distance $L$, the rounds cost in total

$$2(1 + 2 + 4 + \dots + L) = 2(2L - 1) < 4L,$$

since a sum of powers of two up to $L$ is $2L - 1$ (in binary, $1 + 2 + 4 = 111_2 = 1000_2 - 1$).

How big is that last $L$? The round before it, with distance $L/2$, did not go all the way around, so $L/2 < n$, that is $L < 2n$. So the rounds cost less than $4L < 8n$, plus $n$ for the final lap: **fewer than $9n$ rooms** in total.
