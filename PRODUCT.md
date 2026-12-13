# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

delegated: one static HTML file, as asked. No app framework.

## Users

The project authors and their thesis readers, at a desk, checking which encoder is worth keeping before a defense or a demo.

## Product Purpose

SHAWAF compares frozen vision-language models on text-to-tracklet retrieval, then fine-tunes Perception Encoder B/16, then tries depth pruning for query latency. Success is a reader who can follow that story and see the numbers on every dataset we scored, including GPU cost.

## Positioning

A measurement log for this repository, not a model leaderboard product. Numbers come from the runs in this repo. Held-out sets are Alexandria and GroOT. Training never uses them.

## Constraints

- Do not invent scores. A cell that was not run stays blank.
- Alexandria has 129 queries. Differences of a few Rank-1 points are inside the noise already reported in the README.
- Vision-layer pruning invalidates stored gallery embeddings. Text-layer pruning does not.
- Ingestion time is the vision encoder. Query time is the text encoder.
- Call the shipped fine-tune "fine-tuned PE-B", not an internal run name.

## Voice

Plain, the same register as the README. Name the split, the fit, and the checkpoint.

## Assumptions

Inferred from the repository and the request for a clean three-part story. Not a separate interview.
