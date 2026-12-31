---
title: "What a GPU Does, and Why Gamers and AI Researchers Need One"
date: 2026-12-31
categories: ["Hardware"]
image: "/images/gpu-hero.svg"
description: "What a GPU does in plain terms: parallel math for games and AI, how frames and pixels work, integrated vs dedicated cards, and whether you need one."
---

A single frame of your favorite game needs millions of tiny calculations, and your screen redraws it dozens of times every second. Who does all that math? A second processor most computers carry — the GPU.

It sounds like gaming hardware, but the same chip now powers AI assistants, video calls, and photo edits. Let's break down what it actually does, in kitchen terms I can picture.

## CPU vs. GPU: the chef and the line-cook team

The CPU is one brilliant head chef: it can cook any dish, follow any complex recipe, and move on to the next task at remarkable speed — but it works alone, one complicated job at a time.

The GPU is a huge team of line cooks: hundreds or thousands of simple workers, each repeating one easy job, all working at the same time. That "many people working at once" style is what engineers call parallel processing.

The sandwich test makes it concrete. Order 10,000 identical sandwiches: the team finishes while the head chef is still on sandwich number one. Now invent a new recipe from scratch: the head chef wins, because invention needs one flexible mind, not many identical hands.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/gpu-sandwich-test.svg"
       alt="Two assembly lines side by side: one chef slowly assembling a single sandwich, and a long team line producing a row of identical sandwiches on a belt."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Ten thousand identical sandwiches: the team wins; a new recipe: the head chef wins.</figcaption>
</figure>

## How a GPU draws a game frame

Your game's world is a pile of 3D models — simple shapes stored as numbers. A pixel is one tiny dot of light on the screen, and a frame is a complete picture made of all those dots.

To draw a frame, the GPU's many cores work in parallel: each core computes the colors for its share of pixels, deciding which shapes appear there, how light falls on them, and which texture — the surface pattern, like wood grain or skin — wraps them.

Frames per second (FPS) counts how many complete pictures the screen redraws each second; dozens per second keeps motion smooth. Ray tracing is one extra trick where the GPU follows virtual light rays as they bounce, so shadows and reflections behave realistically — heavier math, so games trade quality against FPS.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/gpu-frame-layers.svg"
       alt="A game scene split into three stacked layers: wireframe shapes, colored textures, and bouncing light rays, merging into a finished picture on a screen."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Shapes, textures, and lighting stack into one frame — millions of pixel decisions at once.</figcaption>
</figure>

## Why AI loves GPUs too

An AI model is a giant grid of numbers called weights, and using it means multiplying and adding those numbers millions of times over. Each multiplication is independent of the others, so they can all happen at once — exactly the line-cook skill set.

Kid-friendly example: teaching a computer to recognize a cat. Show it thousands of photos, turn each photo into a grid of numbers, and nudge the weights slightly until cat-photos produce cat-answers. Repeating that nudge across every photo, many times over, is parallel math; a GPU chews through it while a CPU alone would take far longer.

Training happens once, usually in a data center; running the finished model — called inference — happens on phones and laptops, which is why modern devices include small GPUs of their own.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/gpu-ai-cat.svg"
       alt="A grid of numbers feeding an arrow into a simple neural network doodle of connected dots, and a cat face appearing at the output."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Numbers in, adjustments repeated in parallel, cat recognized out.</figcaption>
</figure>

## CPU vs. GPU, side by side

| | CPU (head chef) | GPU (line-cook team) |
|---|---|---|
| **Cores** | A few | Hundreds to thousands |
| **Best at** | One complex task, fast | Many simple tasks at once |
| **Example work** | Opening apps, running code | Drawing frames, AI math |

## Do you actually need one?

Homework, browsing, and video calls are happy with integrated graphics — a GPU built into the CPU chip itself, sharing its budget and power. Games, 3D work, and AI experiments benefit from a dedicated GPU: a separate card with its own memory, called VRAM, which acts like the team's own prep counter so cooks never wait on the main kitchen (see [how to build your first PC on a budget]({{< relref "/blog/how-to-build-your-first-pc-on-a-budget/" >}}) for where a dedicated card physically goes).

Students can also rent GPU time in the cloud: free or low-cost tiers let you run AI experiments without owning hardware. Before buying, check current prices and specs — ranges and use cases matter more than model numbers.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/gpu-integrated-vs-dedicated.svg"
       alt="Two labeled sketches: a CPU chip with a small GPU block inside it, and a separate graphics card with its own memory chips, a student with a laptop beside them."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Integrated graphics live inside the CPU; a dedicated card brings its own memory.</figcaption>
</figure>

## Myth-busters: two quick corrections

**"The GPU is just for games."** Not true: video editing, 3D art, science simulations, and every AI assistant you have used run on the same parallel math. 🍳

**"A better GPU fixes everything."** Only up to a point. A slow CPU, little RAM, or a modest screen can still hold a system back — the chain runs at the speed of its slowest link.

## Where the analogy breaks down

Line cooks improvise and chat; GPU cores follow a fixed recipe in lockstep groups, trading flexibility for sheer numbers. And the CPU itself deserves a closer look: [how a computer's CPU works]({{< relref "/blog/how-a-cpu-works-kitchen-analogy/" >}}) tells the head-chef story through a busy diner kitchen.

## The 30-second recap

- **CPU:** one flexible chef for complex tasks; **GPU:** a crowd of simple cooks for parallel work.
- **Games and AI** both reduce to millions of similar calculations done at once.
- **Integrated graphics** cover everyday work; a dedicated card with VRAM covers games, AI, and creation.

Next time a frame renders or an answer arrives in seconds, picture the line cooks at work. What would you render first: a game world, or a tiny AI that draws your name?