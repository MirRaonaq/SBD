"""Reproduce the punctuation-ablation check with pySBD on neutral text.

The four examples are synthetic, manually segmented, and not a benchmark
representative of general English. This script reports boundary exact-match
precision/recall/F1 for punctuation-retained and punctuation-removed inputs.
"""

from __future__ import annotations

import string

import pysbd


CASES = {
    "easy": [
        "The ferry arrived before noon",
        "Mina checked the map",
        "A cyclist waited nearby",
        "The gate opened at one",
        "Several travelers boarded",
        "Two bags stayed outside",
        "Rain stopped before dusk",
        "A clerk locked the office",
        "The last bus left",
        "Everyone reached home",
    ],
    "medium": [
        "Ravi booked a room for Friday",
        "The train reached the coast at six",
        "His sister joined the trip",
        "They packed light bags",
        "The hotel stored their luggage",
        "A guide suggested a quiet trail",
        "The path crossed a small bridge",
        "They stopped to take photos",
        "Clouds covered the hills",
        "The group turned back early",
        "A cafe served warm soup",
        "Ravi paid with a card",
        "His sister left a generous tip",
        "The bus returned after sunset",
        "They arrived at the hotel safely",
        "The desk clerk had their key",
        "Both travelers felt tired",
        "They planned another visit",
    ],
    "hard": [
        "Dr. Reyes arrived from St. Louis",
        "The meeting began at 9.30",
        "A note from Prof. Chen was waiting",
        "She reviewed the revised plan",
        "The next item was marked 2.5",
        "The team asked for one more example",
        "An answer came from J. Park",
        "Everyone agreed to continue",
    ],
    "very hard": [
        "Alex called Sam after lunch",
        "They were still waiting outside",
        "The message said the room had changed",
        "It had not reached the whole group",
        "Jordan asked what happened next",
        "Taylor said the plan was still active",
        "Nobody knew who had sent the update",
        "They decided to wait together",
    ],
}

PUNCTUATION = str.maketrans("", "", string.punctuation)


def make_text(sentences: list[str], punctuated: bool) -> tuple[str, set[int]]:
    parts = [sentence.rstrip(".") + ("." if punctuated else "") for sentence in sentences]
    text = " ".join(parts)
    if not punctuated:
        parts = [part.translate(PUNCTUATION) for part in parts]
        text = " ".join(parts)
    boundaries: set[int] = set()
    offset = 0
    for part in parts[:-1]:
        boundaries.add(offset + len(part))
        offset += len(part) + 1
    return text, boundaries


def get_boundaries(text: str, segments: list[str]) -> set[int]:
    boundaries: set[int] = set()
    cursor = 0
    for segment in segments[:-1]:
        segment = segment.strip()
        start = text.find(segment, cursor)
        if start < 0:
            raise ValueError(f"Segment not found at expected position: {segment!r}")
        boundary = start + len(segment)
        boundaries.add(boundary)
        cursor = boundary
    return boundaries


def score(expected: set[int], predicted: set[int]) -> tuple[int, int, int, float, float, float]:
    true_positive = len(expected & predicted)
    false_positive = len(predicted - expected)
    false_negative = len(expected - predicted)
    precision = true_positive / (true_positive + false_positive) if true_positive + false_positive else 0.0
    recall = true_positive / (true_positive + false_negative) if true_positive + false_negative else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return true_positive, false_positive, false_negative, precision, recall, f1


def main() -> None:
    segmenter = pysbd.Segmenter(language="en", clean=False)
    totals = {"punctuated": [0, 0, 0], "punctuation-removed": [0, 0, 0]}
    print(f"pySBD {getattr(pysbd, '__version__', 'unknown')} | synthetic smoke test")
    for condition, keep_punctuation in (("punctuated", True), ("punctuation-removed", False)):
        for difficulty, sentences in CASES.items():
            text, expected = make_text(sentences, keep_punctuation)
            predicted = get_boundaries(text, segmenter.segment(text))
            tp, fp, fn, precision, recall, f1 = score(expected, predicted)
            totals[condition][0] += tp
            totals[condition][1] += fp
            totals[condition][2] += fn
            print(
                f"{condition:20} {difficulty:10} "
                f"sentences={len(sentences):2} TP={tp:2} FP={fp:2} FN={fn:2} "
                f"P={precision:.3f} R={recall:.3f} F1={f1:.3f}"
            )
    for condition, (tp, fp, fn) in totals.items():
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        print(
            f"{condition:20} OVERALL TP={tp:2} FP={fp:2} FN={fn:2} "
            f"P={precision:.3f} R={recall:.3f} F1={f1:.3f}"
        )
    expected = {"punctuated": [40, 0, 0], "punctuation-removed": [0, 0, 40]}
    if totals != expected:
        raise AssertionError(f"Unexpected smoke-test result: {totals}")


if __name__ == "__main__":
    main()
