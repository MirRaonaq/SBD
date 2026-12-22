# Sentence Boundary Detection (SBD)

This repository contains the original 2018 course project on sentence boundary
detection without punctuation marks and a small modern follow-up.

## Original project

The 2018 Splitta experiments reported 9/10, 16/18, 6/8, and 1/8 correct
boundaries across four increasingly difficult texts. See the [project site](https://www.mirraonaq.com/SBD.github.io/)
for the historical results and current research summary.

## Modern smoke test

[`benchmarks/modern_pysbd_smoke_test.py`](benchmarks/modern_pysbd_smoke_test.py)
compares pySBD on punctuation-retained and punctuation-removed versions of four
neutral synthetic samples. It is an illustrative, manually labeled smoke test,
not a general benchmark. Setup and limitations are documented in
[`benchmarks/README.md`](benchmarks/README.md).
