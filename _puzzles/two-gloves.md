---
title: "Two Gloves, Three Patients"
description: "A surgeon, three operations, and only two sterile gloves."
date: 2026-12-21
time: 15           # 5, 15 or 60 (minutes)
no_paper: true     # doable in your head
tags: [Light brain teaser]
source: "A friend"
---

A surgeon has to operate on three patients, one after the other, but only has **two sterile gloves**. Each operation only needs one hand.

Any of the four people (the surgeon and the three patients) might carry a disease transmitted through blood. So no one's blood may ever reach anyone else, not even through a glove: once a side of a glove has touched someone's blood, it stays contaminated.

How can the surgeon perform all three operations safely?

<!-- hint -->

The surgeon can wear several gloves at the same time.

<!-- solution -->

The trick is that each glove has **two sides**, and a glove can be turned inside out. Call the gloves A and B.

1. **Operation 1:** put on glove A, then glove B over it. The surgeon's hand only touches the inside of A, and patient 1 only touches the outside of B. The outside of A and the inside of B only touch each other, so they stay clean.
2. **Operation 2:** remove glove B and operate with glove A alone. Its outside is still clean, so patient 2 is safe.
3. **Operation 3:** turn glove B inside out and put it back on, over glove A. Its clean side (the old inside) now faces patient 3. Its contaminated side (patient 1's blood) now touches the outside of glove A (patient 2's blood). These two get mixed, but they only touch each other, never a person.

At every step, each person only touches a clean side or a side carrying their own blood.

{% include puzzles/two-gloves-solution.svg %}

<!-- thoughts -->

A friend first told me this one in a much less clinical version, with a different kind of protection and a different activity. I'll let you imagine the rest.
