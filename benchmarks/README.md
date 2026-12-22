# Modern punctuation-ablation smoke test

This script revisits the project's question with pySBD 0.3.4, a lightweight,
rule-based English sentence segmenter. It uses four neutral, synthetic samples
with manually written reference boundaries. The examples have the same sentence
counts as the 2018 difficulty groups (10, 18, 8, 8); they are replacements, not
the original text.

The script tests each sample twice: once with sentence-final punctuation, and
once with all punctuation removed. It reports exact boundary precision, recall,
and F1. This is a controlled smoke test designed to expose reliance on
punctuation. It is not a representative corpus, a head-to-head comparison with
the 2018 Splitta runs, or evidence of general-purpose accuracy.

Run with Python 3.10+:

```powershell
python -m pip install -r benchmarks/requirements.txt
python benchmarks/modern_pysbd_smoke_test.py
```

In the original run, Splitta correctly identified 9/10, 16/18, 6/8, and 1/8
boundaries across the four difficulty groups. The neutral smoke test found all
40 boundaries with punctuation and none after punctuation was removed. Because
the samples are synthetic and hand-labeled, these numbers illustrate the
failure mode; they should not be interpreted as a benchmark score.

For newer research, see [Segment Any Text (SaT)](https://aclanthology.org/2024.emnlp-main.665/).
SaT is a multilingual model trained to be robust to missing punctuation and
casing. It was not run here: this environment has no downloaded SaT weights,
and PyPI package downloads are currently failing.
