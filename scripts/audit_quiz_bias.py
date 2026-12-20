#!/usr/bin/env python3
"""Report option-length and answer-position signals in article quizzes.

By default the working tree is audited. Pass --compare-ref <git-ref> to run the
same rules against a historical revision and the working tree in one report.
Gradient-scored questions are reported separately and excluded from the
single-best-answer length ratios.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from html import unescape
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog/posts"
LETTERS = "ABCD"


def visible_text(source: str) -> str:
    return re.sub(r"\s+", "", unescape(re.sub(r"<[^>]+>", "", source)))


def attr(tag: str, name: str) -> str:
    match = re.search(r"\b" + re.escape(name) + r'="([^"]*)"', tag)
    return match.group(1) if match else ""


def working_sources() -> list[tuple[str, str]]:
    return [(path.name, path.read_text(encoding="utf-8")) for path in sorted(POSTS.glob("*.html"))]


def revision_sources(ref: str) -> list[tuple[str, str]]:
    names = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", ref, "blog/posts"],
        text=True,
    ).splitlines()
    sources = []
    for name in names:
        if not name.endswith(".html"):
            continue
        source = subprocess.check_output(
            ["git", "-C", str(ROOT), "show", f"{ref}:{name}"], text=True
        )
        sources.append((Path(name).name, source))
    return sources


def audit(sources: list[tuple[str, str]]) -> dict:
    groups = defaultdict(lambda: {
        "n": 0,
        "longest": 0,
        "shortest": 0,
        "long_ties": 0,
        "short_ties": 0,
        "keys": Counter(),
        "long_items": [],
        "short_items": [],
        "gradient_n": 0,
        "top_keys": Counter(),
    })
    all_n = all_longest = all_shortest = long_ties = short_ties = gradient_n = 0
    all_keys = Counter()
    errors = []

    for filename, source in sources:
        episode = filename[:3]
        group = groups[episode]
        questions = re.finditer(
            r'<div\b(?=[^>]*\bclass="[^"]*\bquiz-question\b)'
            r'(?=[^>]*\bid="(TOGAF-[^"]+)")[^>]*>(.*?)</div>',
            source,
            re.S,
        )
        for match in questions:
            qid, body = match.group(1), match.group(2)
            details = re.search(
                r'<details\b(?=[^>]*\bclass="[^"]*\bquiz-answer\b)([^>]*)>', body, re.S
            )
            options = re.search(
                r'<ol\b(?=[^>]*\bclass="[^"]*\bquiz-options\b)[^>]*>(.*?)</ol>',
                body,
                re.S,
            )
            if not details or not options:
                errors.append(f"ERROR missing answer/options {qid}")
                continue
            dtag = details.group(0)
            correct = attr(dtag, "data-correct")
            score_text = attr(dtag, "data-scores")
            answers = re.findall(r"<li\b[^>]*>(.*?)</li>", options.group(1), re.S)
            if len(answers) != 4:
                errors.append(f"ERROR malformed option count {qid}: {len(answers)}")
                continue

            if score_text:
                scores = dict(re.findall(r"([A-D]):([0-5])", score_text))
                if len(scores) != 4 or sorted(scores.values()) != ["0", "1", "3", "5"]:
                    errors.append(f"ERROR malformed gradient scoring {qid}: {score_text}")
                    continue
                top = [letter for letter, score in scores.items() if score == "5"]
                group["gradient_n"] += 1
                group["top_keys"].update(top)
                gradient_n += 1
                continue

            lengths = [len(visible_text(answer)) for answer in answers]
            if correct not in LETTERS:
                errors.append(f"ERROR missing/invalid correct key {qid}: {correct!r}")
                continue
            group["n"] += 1
            group["keys"][correct] += 1
            all_keys[correct] += 1
            all_n += 1
            correct_length = lengths[ord(correct) - 65]
            maximum, minimum = max(lengths), min(lengths)
            max_count, min_count = lengths.count(maximum), lengths.count(minimum)
            if correct_length == maximum:
                if max_count == 1:
                    group["longest"] += 1
                    all_longest += 1
                    group["long_items"].append((qid, lengths, correct))
                else:
                    group["long_ties"] += 1
                    long_ties += 1
            if correct_length == minimum:
                if min_count == 1:
                    group["shortest"] += 1
                    all_shortest += 1
                    group["short_items"].append((qid, lengths, correct))
                else:
                    group["short_ties"] += 1
                    short_ties += 1

    return {
        "groups": groups,
        "n": all_n,
        "longest": all_longest,
        "shortest": all_shortest,
        "long_ties": long_ties,
        "short_ties": short_ties,
        "gradient_n": gradient_n,
        "keys": all_keys,
        "errors": errors,
    }


def report(label: str, result: dict) -> None:
    n = result["n"]
    if label:
        print(f"\n[{label}]")
    print(
        f"ALL {n} one-best-answer questions: uniquely-longest correct "
        f"{result['longest']} ({result['longest']/n:.1%}); uniquely-shortest correct "
        f"{result['shortest']} ({result['shortest']/n:.1%}); "
        f"longest ties {result['long_ties']}; shortest ties {result['short_ties']}; "
        f"excluded gradient-scored questions {result['gradient_n']}"
    )
    print("Single-best answer positions:", dict(sorted(result["keys"].items())))
    notable = []
    for episode in sorted(result["groups"]):
        group = result["groups"][episode]
        if group["n"]:
            if group["longest"] / group["n"] > 0.4 or group["longest"] >= 2 or group["shortest"] >= 2 or episode == "058":
                notable.append(
                    f"{episode}: longest {group['longest']}/{group['n']} "
                    f"({group['longest']/group['n']:.1%}), shortest {group['shortest']}/{group['n']} "
                    f"({group['shortest']/group['n']:.1%}), "
                    f"ties={group['long_ties']} longest/{group['short_ties']} shortest, "
                    f"keys={dict(sorted(group['keys'].items()))}"
                )
                if group["longest"] / group["n"] > 0.4:
                    notable.append("  OVER-40 uniquely-longest correct: " + ", ".join(x[0] for x in group["long_items"]))
        if group["gradient_n"]:
            notable.append(
                f"{episode}: {group['gradient_n']} gradient-scored questions; "
                f"top-score positions={dict(sorted(group['top_keys'].items()))}; "
                "excluded from answer-length ratios"
            )
    if notable:
        print("Notable article counts (episodes with >=2 unique extremes, >40% uniquely-longest, plus mock exams):")
        print("\n".join(notable))
    if result["errors"]:
        print("\n".join(result["errors"]))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--compare-ref",
        metavar="GIT_REF",
        help="audit this historical revision and compare it with the current working tree",
    )
    args = parser.parse_args()
    current = audit(working_sources())
    if args.compare_ref:
        baseline = audit(revision_sources(args.compare_ref))
        report(f"baseline {args.compare_ref}", baseline)
        report("working tree", current)
    else:
        report("working tree", current)
    return 1 if current["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
