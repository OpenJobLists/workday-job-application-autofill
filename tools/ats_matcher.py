#!/usr/bin/env python3
"""Compare a resume against a job description and print keyword overlap & missing terms."""

import argparse
import re
from pathlib import Path

STOPWORDS = {
    "and", "the", "for", "with", "that", "this", "from", "are", "you", "your", "our", "will",
    "have", "has", "years", "senior", "engineer", "experience", "building", "fluent", "hiring", "using",
}


def tokenize(text: str) -> set[str]:
    words = re.findall(r"[a-zA-Z0-9][a-zA-Z0-9.+#/-]{1,}", text.lower())
    return {w.strip(".,;:()") for w in words if w.strip(".,;:()") not in STOPWORDS and len(w) > 2}


def main() -> int:
    parser = argparse.ArgumentParser(description="Score keyword overlap between a resume and job description.")
    parser.add_argument("resume", type=Path)
    parser.add_argument("job_description", type=Path)
    args = parser.parse_args()

    res_tokens = tokenize(args.resume.read_text(encoding="utf-8"))
    jd_tokens = tokenize(args.job_description.read_text(encoding="utf-8"))
    matched = sorted(res_tokens & jd_tokens)
    missing = sorted(jd_tokens - res_tokens)
    score = (len(matched) / len(jd_tokens) * 100) if jd_tokens else 0.0

    print(f"ATS Keyword Match Score: {score:.1f}% ({len(matched)}/{len(jd_tokens)} terms)")
    print("-" * 52)
    print(f"Matched ({len(matched)}): {', '.join(matched)}")
    print(f"Missing ({len(missing)}): {', '.join(missing)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
