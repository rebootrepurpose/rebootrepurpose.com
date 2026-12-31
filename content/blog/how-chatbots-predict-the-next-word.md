---
title: "How Chatbots Predict the Next Word"
date: 2026-12-31
categories: ["AI"]
image: "/images/chat-hero.svg"
description: "How chatbots predict the next word: tokens, ranked guesses, the generation loop, temperature, context limits, myths, and smart-use tips for students."
---

Your phone suggests the next word as you text. A chatbot does the same thing, only far better, and it does it again and again until it has written a whole essay.

## The autocomplete on steroids

A large language model (LLM) is software trained on huge amounts of text to predict the next token — the small piece of a word or sentence — given everything written so far. It is not a single trick but a family of tools, and the cousin post [what AI actually is](/blog/what-ai-actually-is-and-what-it-isnt/) explains the bigger picture.

Keyboard autocomplete predicts one word; this loop predicts hundreds in a row. Training the library-sized pattern file runs on piles of chips at once — the parallel muscle behind [what a GPU does](/blog/what-a-gpu-does-and-why-gamers-and-ai-researchers-need-one/). My mental image is a player of a "finish the sentence" game: the training text is the giant library the player has read, and every answer comes from ranked guesses shaped by that reading.

## Words become tiles: tokens

Text is split into tokens before a model sees it: small pieces like whole words or parts of words, stored like puzzle tiles. "Chatbot" might arrive as two tiles, "chat" and "bot", and rare words often split into more tiles than common ones. Counting tiles matters because models work tile by tile, not letter by letter.

Because tiles carry meaning in combinations, the same tile can play different roles in different sentences: "run" is an action in one sentence and a noun in another.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/chat-tokens.svg"
       alt="Hand-drawn sentence split into numbered puzzle tiles: The, cat, sat, on, the, with an empty slot waiting at the end."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">A sentence split into tiles, with an empty slot waiting for the next guess.</figcaption>
</figure>

## Let's guess together

Work through the sentence "The cat sat on the ..." with made-up probabilities — numbers I invented to show the shape, not measurements:

| Guess | Made-up probability |
| --- | --- |
| mat | 40% |
| floor | 25% |
| pillow | 15% |
| pizza | 5% |

The tallest guess wins most often, but the short list stays alive: sometimes the 5% tile is exactly the twist a story needs.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/chat-guess-chart.svg"
       alt="Hand-drawn bar chart doodle of next-word guesses: tall bar for mat, shorter bars for floor and pillow, a tiny one for pizza."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Ranked guesses for the next tile — the tallest bar wins most often.</figcaption>
</figure>

## The loop: how a whole answer gets written

1. Guess — rank every possible next tile by probability, given the text so far.
2. Pick — choose from the top guesses, with a bit of randomness for variety.
3. Add — append the chosen tile to the sentence.
4. Repeat — the longer sentence becomes the input for the next guess, and the loop runs until the answer is done.

The loop is why answers appear word by word instead of all at once: each written tile changes the next round of guesses.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/chat-loop.svg"
       alt="Hand-drawn circular arrow loop labeled guess, add, guess again, with a small sentence growing at the center."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Guess, add, guess again — the loop that writes whole answers.</figcaption>
</figure>

## Dial the randomness: temperature

Temperature is the dial that controls how bold those picks are. Low temperature means safe and predictable — "mat" every time; high temperature means more creative and riskier — sometimes "pizza" lands on a mat sentence. I think of it like a volume knob for risk: quiet for facts, loud for stories.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/chat-temperature-dial.svg"
       alt="Hand-drawn temperature dial from safe on the left to wild on the right, with a needle resting in the middle."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">The randomness dial: safe and predictable on one end, wild and creative on the other.</figcaption>
</figure>

## Why it sounds smart, and why it slips

Language patterns carry more than word order: they capture facts, style, and reasoning-like patterns, which is why answers can sound reasoned. Training adds one more layer: models are further tuned with human feedback to be helpful and follow instructions.

But the model can still produce confident but false statements — hallucinations — because guessing fluent tiles is not the same as knowing truth. And conversation memory has a limit: the context window is how much text the model can consider at once, like a desk that holds only so many pages; when a chat forgets its start, the desk is simply full.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/chat-confident-wrong.svg"
       alt="Hand-drawn sketch of a confident chat bubble with a checkmark over a wrong label, beside a small amber cross."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Fluent and confident, still wrong: the hallucination slip.</figcaption>
</figure>

## Myth-busters

**"It looks up answers in a database."** Generally not: the model generates from patterns; it only retrieves stored text when a search tool is connected.

**"It thinks and feels like a person."** No feelings, no body, no childhood — only trained patterns stored as numbers.

**"If it sounds confident, it is correct."** Confidence is tone, not truth: verify important facts against a second source.

## How to use chatbots smartly

My rules before trusting an answer:

- Check important facts against a second source.
- Do not share personal information like names, addresses, or passwords.
- Follow your school's rules on which assignments allow chatbots.
- Treat the first answer as a draft and ask for revisions.
- Use the chatbot to learn, not to skip learning: explain the result back in your own words.

## Where the analogy breaks down

The player understands what sentences mean; the chatbot has no understanding of meaning in the human sense, and it looks nothing up unless a search tool is connected.

## Recap

- **One job, repeated:** a chatbot predicts the next token, adds it, and repeats — whole answers emerge from the loop.
- **Tokens and temperature:** text arrives as puzzle-tile pieces, and the randomness dial decides how bold each pick is.
- **Smart and fallible:** patterns capture facts and style, yet confident false statements and a limited context window remain.

Next time a chatbot finishes a sentence for you, picture the tile pile and the ranked guesses behind each word. Which feature would you test first: your phone's word suggestions, or a chatbot explaining a homework step?