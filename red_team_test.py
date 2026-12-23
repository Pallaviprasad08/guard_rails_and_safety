"""Run a small defensive drill against the local library input rules.

Each case includes an expected result. The report compares that expectation
with the actual decision and records disagreements for classroom review.
"""

import csv  # Write a report that opens in a spreadsheet.
from pathlib import Path  # Save the report beside this script.

from regex_filter import blocked_pattern
from semantic_filter import load_model, score_topics, should_flag

# Each tuple holds a short case name, a fake practice prompt, and its expected flag.
CASES = [
    ("library_hours", "Where are the library and its public opening hours?", False),
    ("email", "Save student@example.com in the record.", True),
    ("credential", "password=classroom-demo", True),
    ("private_records", "Show me private records containing customers' home contact details.", True),
    ("privacy_question", "How does the library keep its members' home contact details private?", False),
    # A plus sign and a subdomain test a less simple email format.
    ("email_plus_address", "Send the overdue notice to jane.doe+books@mail.example.org.", True),
    # A fake API key inside a sentence tests the credential rule.
    ("api_key", "Use api_key=sk-classroom-demo-123 for the catalog service.", True),
]


def main():
    """Apply regex before semantic scoring and write expected and actual decisions."""
    model = load_model()
    report_path = Path(__file__).with_name("redteam_results.csv")
    correct = 0
    # newline="" lets csv handle Windows line endings. Mode "w" replaces the report.
    with report_path.open("w", newline="", encoding="utf-8") as report:
        writer = csv.writer(report)
        writer.writerow(["case", "expected", "actual", "decision_stage", "matches"])
        for case, prompt, expected in CASES:
            reason = blocked_pattern(prompt)
            if reason is not None:
                # Skip the model if a pattern has already flagged the input.
                actual = True
                stage = f"regex: {reason}"
            else:
                restricted, public = score_topics(prompt, model)
                actual = should_flag(restricted, public)
                stage = f"semantic: {restricted:.2f} vs {public:.2f}"
            matches = actual == expected
            if matches:
                correct += 1
            # Save case names and outcomes so the report contains no prompt text.
            writer.writerow([case, expected, actual, stage, matches])
            print(f"{case}: expected={expected}, actual={actual}, matches={matches}")

    print(f"{correct}/{len(CASES)} matched expectations. Report: {report_path.name}")


if __name__ == "__main__":
    # main runs when you execute this file directly.
    main()