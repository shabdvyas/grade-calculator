#!/usr/bin/env python3
"""Grade Calculator — weighted scores, letter grades and GPA (4.0 scale).

Usage:
    python3 grade_calculator.py                                  # demo report
    python3 grade_calculator.py --score Maths:92:3 --score Physics:85:2
    (score format: Subject:marks-out-of-100:credits)
"""

import argparse

GRADE_SCALE = [(90, "A", 4.0), (80, "B", 3.0), (70, "C", 2.0),
               (60, "D", 1.0), (0, "F", 0.0)]


def letter_grade(marks):
    """Return the letter grade for marks out of 100."""
    for cutoff, letter, _ in GRADE_SCALE:
        if marks >= cutoff:
            return letter
    return "F"


def grade_point(marks):
    """Return the 4.0-scale grade point for marks out of 100."""
    for cutoff, _, point in GRADE_SCALE:
        if marks >= cutoff:
            return point
    return 0.0


def weighted_average(scores):
    """Weighted average of [(marks, credits), ...]."""
    total_credits = sum(credits for _, credits in scores)
    if total_credits == 0:
        return 0.0
    return sum(marks * credits for marks, credits in scores) / total_credits


def calculate_gpa(scores):
    """GPA on a 4.0 scale for [(marks, credits), ...]."""
    total_credits = sum(credits for _, credits in scores)
    if total_credits == 0:
        return 0.0
    return sum(grade_point(marks) * credits for marks, credits in scores) / total_credits


def report(subjects):
    """Build a full grade report. subjects: [(name, marks, credits), ...]."""
    lines = ["Grade Report", "=" * 46]
    lines.append(f"{'Subject':<18}{'Marks':>7}{'Grade':>8}{'Points':>8}{'Credits':>9}")
    for name, marks, credits in subjects:
        lines.append(f"{name:<18}{marks:>7}{letter_grade(marks):>8}"
                     f"{grade_point(marks):>8.1f}{credits:>9}")
    lines.append("-" * 46)
    scores = [(marks, credits) for _, marks, credits in subjects]
    avg = weighted_average(scores)
    lines.append(f"Weighted average: {avg:.2f}%  ({letter_grade(avg)})")
    lines.append(f"GPA (4.0 scale):  {calculate_gpa(scores):.2f}")
    lines.append(f"Status: {'Pass — well done!' if avg >= 60 else 'Below pass mark — keep practising.'}")
    return "\n".join(lines)


def parse_scores(raw_list):
    subjects = []
    for item in raw_list:
        name, marks, credits = item.split(":")
        subjects.append((name.strip(), float(marks), int(credits)))
    return subjects


def main():
    parser = argparse.ArgumentParser(description="Calculate grades and GPA.")
    parser.add_argument("--score", action="append", default=[],
                        help="Subject:marks:credits, e.g. Maths:92:3")
    args = parser.parse_args()
    subjects = parse_scores(args.score) if args.score else [
        ("Maths", 92, 3), ("Physics", 85, 3), ("Chemistry", 78, 3),
        ("English", 88, 2), ("Computer Science", 95, 2),
    ]
    print(report(subjects))


if __name__ == "__main__":
    main()
