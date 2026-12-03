# Data-Driven Analysis

## Overview

A full physics-based run of SWAT+gwflow is expensive. When a stakeholder asks *"what if we released here instead, at half the volume?"*, waiting on a complete simulation for every variation does not scale.

The data-driven layer answers from the runs that are **already done**, and sends only the questions no run covers to the physical model. Today it works for **Pecos streamflow**: it reads a question in plain language, finds the matching SWAT+gwflow run and reports how the river changes.

No machine-learning model is trained yet. The base today is the set of physical runs plus one rule found in them: the share of a discharge that reaches each point of the river does not depend on the volume (see below).

<!-- SPLIT:hero -->

## What works today

Pecos, streamflow only.

<!-- SPLIT:live-cards -->

## What the runs show

For every volume between **0.84 and 25 MGD**, the fraction of a discharge that reaches a given point is the same. Only the site matters:

| Release site | Share reaching the Girvin gauge | Share reaching the river mouth |
|---|---|---|
| A | 56 % | 43 % |
| B | 72 % | 55 % |
| C | 100 % | 76 % |

With this, a surrogate of the model can answer any volume inside that range without another run.

## What comes next

<!-- SPLIT:roadmap-cards -->

## Inputs and outputs

| | Today | Later |
|---|---|---|
| **Inputs** | release site, volume, calendar (whole year, dry year 2003, June to September), observed USGS flow | recent years, other binaries of SWAT+ |
| **Outputs** | flow change at 10 points, share of the discharge reaching each gauge, share of the river that is discharged water, flow-duration curves, monthly changes | salinity, probability of passing a threshold |

<!-- SPLIT:limits -->

## Limits to keep in mind
