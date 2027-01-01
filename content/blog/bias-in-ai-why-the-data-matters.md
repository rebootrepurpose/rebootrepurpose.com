---
title: "Bias in AI: Why the Data Matters"
date: 2026-12-31
categories: ["AI"]
image: "/images/bias-hero.svg"
description: "Bias in AI explained with a cookbook analogy: where unfair patterns sneak into training data, why they hurt people, how teams fix them, and myths to skip."
---

Imagine learning what a "lunch" looks like from photos of only one country's food. You would get confused by everyone else's. That is how AI can go wrong — and the fix starts with the examples it learns from.

## AI learns from examples

Think of training data as a cookbook collection: the recipes an AI studies to learn what "normal" looks like. Labels are the notes the collection's authors write beside each recipe, and those notes carry the authors' opinions. If the collection features one place's cooking only, the AI treats that place as normal — the recipes that were never included simply do not exist in its world. I keep this analogy handy because bias is easier to see in a shelf of cards than in code. Shelves make the point visible: count the cards and notice whose cooking is missing.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/bias-shelves.svg"
       alt="Hand-drawn two shelves of recipe cards: one all amber, one mixed colors."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">One shelf from a single place, one shelf from many — compare the collections.</figcaption>
</figure>

## Where bias sneaks in

Bias here means systematic unfairness in results: the same kind of mistake repeating for the same kind of example. It rarely arrives from one villain; it seeps in through several doors at once.

| Source | Simple example | Cookbook version |
| --- | --- | --- |
| Unbalanced data | a photo app that works better for some faces or skin tones | a shelf missing half the world's recipes |
| Historical bias | a hiring or loan tool that copies old patterns | a list reprinted from an older, narrower edition |
| Labeling bias | a voice assistant that understands some accents less well | authors' notes carrying their opinions |
| Design choices | what a product measures — and what it skips | which recipes the collector chose to include |

Historical bias is the subtlest: the data already contains society's older unfairness, so a model trained on it repeats those patterns without noticing. Design choices matter too — measuring some things and skipping others decides which mistakes the tool can even see.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/bias-sources.svg"
       alt="Hand-drawn four doodle icons: uneven piles, a clock, a speech bubble, a ruler."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Four doors bias walks through: piles, history, notes, and measurements.</figcaption>
</figure>

## Why it matters

Biased results become unfair decisions in ordinary life: who gets the interview, the loan, the correction, the recommendation. People miss opportunities they earned, and a group that keeps stumbling through a tool slowly stops trusting it. Fairness is not an extra feature added after shipping — it is part of whether the tool works at all. The cost also compounds: a wrong first impression in school or at a future job sticks longer than a single error.

## What people do about it

1. Gather varied data — recipes from many places, collected before deciding what "normal" is.
2. Test across groups — check results for each group, not just the overall average, so quiet failures surface.
3. Build diverse teams — more cooks at the table means more blind spots found before shipping.
4. Keep humans in review — a person checks outputs against context the data cannot see.
5. Be transparent — state what the tool can and cannot do, in language users understand.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/bias-tasting.svg"
       alt="Hand-drawn bot tasting dishes from three bowls representing many kitchens."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">One taster checking pots from many kitchens — testing across groups.</figcaption>
</figure>

Honest limits matter here: no collection is perfectly neutral, and fixing one problem can create another. Care and iteration replace any single perfect fix, so fairness is a habit, not a checkbox.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/bias-toolkit.svg"
       alt="Hand-drawn fix-it toolkit: colored cards, a checklist, and an eye."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">The toolkit: varied data, group testing, and human review side by side.</figcaption>
</figure>

## What you can do

- Question results: ask which examples a tool learned from — my first question when an answer feels off.
- Report problems: when a tool stumbles over your group, tell someone; a screenshot and a description help.
- Contribute: fairer datasets and open projects welcome careful collectors who note what is missing.
- Keep the habit public: reporting is not complaint-only — makers often ship fixes from notes that arrive politely and precisely.
- Teach the habit: explain the shelf analogy to a friend; noticing bias is a skill that spreads.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/bias-report.svg"
       alt="Hand-drawn student raising a hand beside a speech bubble reading report it."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Raising a hand: reporting a stumble helps the next collection.</figcaption>
</figure>

## Myth-busters

**"Computers are always objective."** Not quite: machines repeat what the data and design contain — objectivity is a goal someone works toward, never a default state.

**"Bias only comes from bad people."** Not quite: a careful collector with a narrow shelf still bakes in narrowness; intent does not protect the output.

**"You can remove bias completely."** Not quite: every step involves choices, so fairness needs ongoing attention rather than one final fix. Each release re-opens the same choices, so the habit of asking matters more than any single fix.

## Where the analogy breaks down

Real bias can hide inside apparently complete data, and data can reflect unfair patterns from society — not just missing items.

## Recap

- **Cookbooks:** AI learns from example collections; lopsided or missing collections bake in a narrow "normal."
- **Sources:** unbalanced data, history, labels, and design choices all carry bias into results.
- **Fixes and care:** varied data, group testing, diverse teams, human review, and honest limits keep tools fairer.

Next time a tool "knows" something about you, ask which cookbook it learned from — and which recipes were left out. Write the question down; answering it builds the habit. If you spotted a tool that stumbles over your group, what would you tell its makers?