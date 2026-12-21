---
title: "A Transformer Without Positions"
description: "What does a language model learn if it never knows where its tokens are?"
date: 2026-12-26
time: 15           # 5, 15 or 60 (minutes)
no_paper: true     # doable in your head
tags: [Deep learning]
source: "A discussion with friends"
---

Take a decoder-only transformer, the architecture behind GPT-style language models. Train it on text, as usual, to predict the next token, but **without any positional encoding**.

What happens? Does it still learn something useful? Could it even work as well as a normal language model?

This one is a thought experiment: there is no single exact answer. I would be happy to discuss about it.

<!-- hint -->

A decoder-only transformer reads a sequence of tokens and, at every position, predicts the next one. Each token is first turned into a vector, its **embedding** $e(w)$. The layers then mix these vectors with **self-attention**: at position $i$, the model takes a weighted average of the vectors of the tokens, with weights given by how well each token matches what position $i$ is looking for. In a decoder, a **causal mask** restricts position $i$ to the tokens at positions $1, \dots, i$. Otherwise, it could simply read the token it has to predict.

The weighted average itself does not care about order: averaging over the same tokens in a different order gives the same result. Yet natural language has an order: "dog bites man" is not "man bites dog". So we add a **positional encoding**: a vector $p_i$ that depends only on the position $i$, added to the embedding of the token at that position:

$$x_i = e(w_i) + p_i.$$

{% include puzzles/no-positions-input.svg %}

In the original transformer, $p_i$ is made of sines and cosines of $i$ at different frequencies: $p_{i, 2k} = \sin(i / 10000^{2k/d})$ and $p_{i, 2k+1} = \cos(i / 10000^{2k/d})$, where $d$ is the size of the vectors. In GPT-2, $p_i$ is simply learned. Most recent LLMs use RoPE instead, which rotates the queries and keys by an angle proportional to the position. Either way, the model is told where each token sits.

The question is what happens when we remove $p_i$ entirely.

<!-- solution -->

### It still learns something

The model at position $i$ sees exactly the tokens before it. Even if it lost all sense of order, it would predict the next token from the *bag* of previous words. That already goes a long way: the topic, the vocabulary, the names that appeared so far. Predicting a next token that makes sense given the past is still an interesting learning task.

### It can even learn the order

Without the mask, as in an encoder like BERT, removing positions really makes the model blind to order: every token sees all the others, so shuffling the input just shuffles the outputs.

The causal mask changes this. When the model reads "dog bites man", it computes one representation per token, and each token only sees the ones before it: *dog* sees {dog}, *bites* sees {bites, dog}, *man* sees {bites, dog, man}. In "man bites dog", *man* sees {man}, *bites* sees {bites, man}, *dog* sees {bites, dog, man}.

{% include puzzles/no-positions-orders.svg %}

So when the model predicts the word after the third one, it does not only get the bag {bites, dog, man}: it gets each word together with what that word could see. The order is hidden in there: the word that saw only itself came first, the one that saw two words came second, and so on. Since the order matters to predict the next word, training pushes the model to recover it.

So in principle, a decoder without positional encoding can rebuild the order of the tokens and work normally.

### Has anyone tried?

Yes. [Haviv et al. (2022)](https://arxiv.org/abs/2203.16634) trained decoder-only language models without positional encoding, from 125M to 1.3B parameters. They were only slightly worse than the same models with positional encoding, and probes showed that they learn absolute positions inside the network. Encoders trained without positional encoding, as masked language models, did not manage it. The authors point to the causal mask as the reason.

[Kazemnejad et al. (2023)](https://arxiv.org/abs/2305.19466) went further: on small reasoning and arithmetic tasks, decoders without positional encoding generalized better to sequences longer than those seen in training than decoders with the usual encodings.

So the model works almost normally: the causal mask hides the order inside the attention.

<!-- thoughts -->

This one is different from the others: it is a thought experiment, not a puzzle with an exact answer. It came up while I was discussing LLM architectures with friends.

Our conclusion was that the model would still be conditioned on the previous tokens, and might even rebuild their order on its own. We never ran the experiment ourselves.
