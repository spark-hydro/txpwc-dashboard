# Data-Driven Analysis

## Overview

When someone asks *"what if we released treated water here, at this volume, in a dry year?"*, a full SWAT+gwflow simulation can take a long time. This tool answers from the **14 release scenarios already simulated**, each for two sets of years (2003–2009 and 2022–2025), in seconds, in English or Spanish, and says plainly when no finished simulation covers the question. Every release in it is a hypothetical scenario, not a proposal.

Today it covers **Pecos streamflow**. Salinity and water quality are not included yet.

<!-- SPLIT:hero -->

## What do you want to know?

Pick the question closest to yours. Each button opens the tool in its **Example: Pecos** tab.

<!-- SPLIT:question-cards -->

## What the runs show

For every volume between **0.84 and 25 MGD**, the fraction of a discharge that reaches a given point is the same. Only the release site, and the period of the run, matter:

| Release site | Reaching the Girvin gauge | Reaching the river mouth, 2003–2009 | Reaching the river mouth, 2022–2025 |
|---|---|---|---|
| A, Orla / Salt Creek | 56 % | 43 % | 37 % |
| B, Pecos / Barstow | 72 % | 55 % | 48 % |
| C, Girvin | 100 % | 76 % | 67 % |

The share at Girvin is the same in both periods; the share at the mouth is lower in the recent years. The tool answers with 2022–2025 unless you ask for 2003–2009. For example, of every 10 MGD released at site B, about 7.2 MGD is still in the river at Girvin. Because the fraction does not change with volume, a surrogate of the model can answer any volume inside the range without another run.

## How it answers

1. **You ask**, by typing or speaking: *"Release 10 MGD at site B"*, or *"Libera 10 MGD en el sitio B"*.
2. **The equations weigh the finished runs.** Each run gets a score from what you wrote and becomes a probability (equation E1). Runs whose site, volume, schedule or years differ from your words are ruled out.
3. **It decides how to reply** (equations E1 to E4):
   - one run clearly matches: it answers with that run's numbers;
   - it is unsure: it asks the one question that helps most;
   - no run fits: it declines. It never fills the gap with a guess.
4. **You can check the arithmetic.** The **"Why this reply?"** panel shows the scores and probabilities behind every reply. The same equations are also shown over the 16 states of a recorded test case.

### How it differs from a general chat assistant

| | A general chat assistant | This tool |
|---|---|---|
| Where the numbers come from | Generated text, which can sound right and be wrong | Only the finished SWAT+gwflow runs (14 scenarios, two periods) |
| When it is unsure | May answer anyway | Asks one question, or declines |
| Can you see why | Not usually | Every reply has its arithmetic on screen |
| Where your question goes | Often a company server | Stays in your browser |

No machine-learning model is trained here. The base is the physical runs, a rule found in them (the constant fraction above) and the decision equations. In the recorded 16-state test case, the costs of asking and of a wrong answer are assumptions, so that case shows how the decisions behave, not a measured accuracy.

## Your questions stay on your computer

<!-- SPLIT:privacy-cards -->

The same page can also scan your own SWAT+, SWAT2012 or MODFLOW model folder for known problems before you run it, with the same privacy.

## What comes next

<!-- SPLIT:roadmap-cards -->

## Inputs and outputs

| | Today | Later |
|---|---|---|
| **Inputs** | release site, volume, calendar (whole year, dry year 2003, June to September), observed USGS flow | other binaries of SWAT+ |
| **Outputs** | flow change at 10 points, share of the discharge reaching each gauge, share of the river that is discharged water, days with almost no flow before and after, month-by-month flow at Girvin, 2003–2009 against 2022–2025, flow-duration curves | salinity, probability of passing a threshold |

<!-- SPLIT:limits -->

## Limits to keep in mind
