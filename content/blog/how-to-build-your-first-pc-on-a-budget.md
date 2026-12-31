---
title: "How to Build Your First PC on a Budget"
date: 2026-12-31
categories: ["Hardware"]
image: "/images/pc-build-hero.svg"
description: "Build your first PC on a student budget: parts you need, a sample spending split, used-part savings, compatibility checks, and a step-by-step build."
---

I saved for months, shopped used where it made sense, and built my first PC at the kitchen table for less than a new phone costs. No lab, no helper — just a screwdriver, a tutorial kept open on my phone, and enough patience to seat every part twice.

Here's the whole plan in order: what goes inside, how to split a student budget, where used parts pay off, and the build itself from empty case to first boot.

## What is a PC made of? (a body, roughly)

Think of a PC as a small body with one job per member. The CPU is the brain, the chip that runs instructions. The GPU is the artist, drawing every frame you see; some CPUs include modest built-in graphics, so a separate GPU is optional for lighter work.

RAM is short-term memory and the SSD is long-term memory (a deeper walk-through lives in [RAM vs. Storage]({{< relref "/blog/ram-storage-whats-the-difference/" >}})): one holds whatever is open right now, the other keeps files safe when power is off. The motherboard is the nervous system, the board every part plugs into. The power supply (PSU) is the heart, converting wall power into the voltages parts need. The case is the skeleton and fans are the lungs, moving air so nothing overheats.

Outside the box sit three more: monitor, keyboard, mouse — the parts you are least likely to need new, since an older setup usually still works.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/pc-build-exploded.svg"
       alt="Exploded view of a desktop PC pulled apart along a line: case, power supply, motherboard with CPU and RAM, graphics card, and SSD, each labeled."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">The same machine pulled apart: brain, artist, memory, nerves, heart, skeleton, lungs.</figcaption>
</figure>

## Step 1: Pick a purpose, then a budget

Decide the job before the parts: homework and browsing, gaming, or creating like video and code. Each pulls the budget differently — gaming leans on the GPU, creating on the CPU and RAM.

Then set a ceiling you can actually reach and split it on purpose. Here is an example split for a balanced student build, shown as percentages so it survives price changes:

| Share | Part | Why |
|---|---|---|
| 45% | CPU + GPU | where the work happens |
| 15% | Motherboard | compatibility anchor |
| 10% | RAM | two sticks, not four |
| 10% | Storage | an SSD, sized to taste |
| 8% | Power supply | quality over wattage bragging |
| 7% | Case + cooling | airflow before looks |
| 5% | Peripherals + OS | reuse what works |

*Example split only — check current prices before buying anything.* The rule of thumb: spend where the work happens, save where it doesn't show.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/pc-build-budget.svg"
       alt="Hand-drawn pie chart of the example budget split: a 45 percent slice for CPU and GPU, 15 percent for the motherboard, smaller slices for RAM, SSD, PSU, case, and peripherals, with a calculator doodle labeled check prices."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">A sample budget split, drawn as a doodle rather than a rule.</figcaption>
</figure>

## Step 2: Choose compatible parts

Three checks keep a build from dead-on-arrival. The CPU's socket — the matching layout of pins and slots — must fit the motherboard. The RAM type, DDR4 or DDR5, must match the board; the notches sit in different places so each fits only one way. And the PSU must supply enough watts for every part, with headroom to spare.

A free tool such as PCPartPicker flags mismatches as you pick parts, which saves returns, spare trips, and regret.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/pc-build-compatibility.svg"
       alt="Puzzle pieces showing compatibility: a CPU socket piece joining a motherboard piece, DDR4 and DDR5 sticks with notches in different places, and a crossed-out mismatched pair."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">Compatibility as puzzle pieces: matching sockets and RAM types click, mismatches don't.</figcaption>
</figure>

## Step 3: Save money smartly

Buy used from trusted sellers with ratings and a clear return window, and test early — the risks are no warranty and hidden wear. Choose a CPU with integrated graphics and skip the GPU entirely for a homework machine. Skip RGB lighting, which is paid-for prettiness. Reuse the monitor, keyboard, and mouse from an older setup. And watch sales around holidays; prices dip while the parts list stays the same.

## Step 4: Build it, step by step

Work on a clean table with good light and one screwdriver, and touch a metal object now and then to shed static — a quick zap of built-up electricity that parts hate.

1. Outside the case, seat the CPU in its socket and lower the retention frame.
2. Install the RAM until both clips click on each stick.
3. Add the storage: an M.2 stick plugs straight into the board, a 2.5-inch SSD screws into a bay.
4. Clip in the I/O shield — the plate covering the board's back ports — then lay the board onto its standoffs, the small brass spacers that keep it off the metal.
5. Install the PSU and route its cables behind the tray.
6. Slide the GPU into the top long slot and screw it down.
7. Connect the cables: the wide 24-pin board plug, the CPU power, GPU power, and the front-panel plugs.
8. First boot with the monitor plugged into the GPU, not the motherboard.
9. Install the operating system from a USB stick, then run updates and install drivers so every part behaves.

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/pc-build-steps.svg"
       alt="Five-panel comic strip of the build: prep the table, seat the CPU and RAM, mount the motherboard, add the power supply and GPU, then press the power button."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">The build in five beats, from empty table to first power press.</figcaption>
</figure>

<figure class="inline-figure" style="margin: 1.5rem 0;">
  <img src="/images/pc-build-first-boot.svg"
       alt="A powered PC case with three glowing fans beside a monitor showing a smiling check mark, with a thumbs-up hand entering the frame."
       width="900" height="506" loading="lazy">
  <figcaption style="margin-top: 0.6rem; font-size: 0.9rem; color: var(--text-muted);">The payoff: lights, fans, and a screen that says hello.</figcaption>
</figure>

## Oops moments (and how to dodge them)

Forgetting the I/O shield or standoffs before the board goes in means pulling everything out again. RAM that looks seated but isn't is the classic no-boot cause: push until both clips click. And plugging the monitor into the motherboard while a GPU is installed gives a black screen, because the board's ports stay idle.

Handle CPU pins gently and keep the protective cap on until seating. For safety: ask a parent or guardian for the heavy lifting and the first power-on, and never open the power supply itself — its internals hold a charge even unplugged. 🛠️

## The 30-second recap

- **Purpose first,** then a budget split weighted toward CPU and GPU.
- **Match socket, RAM type, and PSU watts,** and let a compatibility tool double-check.
- **Build outside-in** on a clean table, reuse peripherals, and save the receipts.

A first build teaches more than it costs, and the second one is faster, cheaper, and calmer — and if the screwdriver feels intimidating, [why we hand kids a screwdriver]({{< relref "/blog/why-we-hand-kids-a-screwdriver/" >}}) shows how small the first steps can be. What part would top your own build list?