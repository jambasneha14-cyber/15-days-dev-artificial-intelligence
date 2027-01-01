"""Construct reproducible reports from product workflows and observed symptoms."""

from pathlib import Path
import pandas as pd
from datetime import date, timedelta

AREAS = """invoice editor|change the billing address|invoice draft
project board|move a ticket to Done|task card
team directory|invite a new member|member profile
travel planner|change the departure date|itinerary
file manager|rename a folder|folder entry
calendar|reschedule a meeting|event
reading list|bookmark an article|saved link
product catalogue|update a sale price|product listing
course portal|submit an assignment|submission
support inbox|reply to a customer|conversation""".splitlines()
SYMPTOMS = """User interface|overlapping controls|the toolbar covers the save button|I cannot reach Save behind the floating menu|footer hides the title
Navigation|back loses context|Back sends me to the homepage|browser history skips the previous view|a deep link returns 404
Data validation|blank input accepted|a required field accepts spaces|there is no error on whitespace-only input|valid accented names are rejected
Performance|slow response|the page freezes for ten seconds|there is a long delay before controls respond|memory grows on each visit
Documentation|obsolete instructions|the help page mentions a removed menu|the guide still uses the old navigation|the example link is broken
Accessibility|keyboard trap|Tab cycles inside the dialog|keyboard users cannot exit the popup|the icon has no accessible name
Data storage|lost changes|the latest edit disappears after refresh|reopening restores an older version|two copies are stored
Application crashes|unexpected exit|the app closes without warning|the window vanishes with no error message|opening a second tab triggers an exception
Search functionality|case-sensitive lookup|uppercase queries find nothing|results appear only with lowercase terms|sorting ignores relevance
Responsive design|mobile overflow|the right edge is cut off on phones|horizontal scrolling is needed at 360 pixels|landscape mode shows an empty column""".splitlines()


def generate():
    rows = []
    pairs = []
    for i, area in enumerate(AREAS):
        section, action, item = area.split("|")
        for j, line in enumerate(SYMPTOMS):
            category, bug, first, second, other = line.split("|")
            reports = [
                (
                    f"{section} · {bug}",
                    f"When I {action}, {first}. Reproduced twice in Chrome.",
                ),
                (
                    f"Problem with my {item}",
                    f"Can someone check the {section}? {second.capitalize()} when I try to {action}.",
                ),
                (
                    f"{first.capitalize()} in {section}",
                    f"Steps to reproduce on Firefox — open the {item}, then {action}. Still happening after clearing cookies.",
                ),
                (
                    f"{item.capitalize()} regression",
                    f"On the latest build of the {section}, {second}. Yesterday I could {action} without trouble.",
                ),
                (
                    f"{section} report",
                    f"While trying to {action} I noticed that {other}. This affects the {item} even in a new account.",
                ),
            ]
            base = len(rows) + 1
            for k, (title, body) in enumerate(reports):
                rows.append(
                    [
                        base + k,
                        f"demo/{section.replace(' ','-')}",
                        title,
                        body,
                        category,
                        "closed" if (base + k) % 4 == 0 else "open",
                        date(2025, 1, 1) + timedelta(days=(base + k) // 2),
                        f"G{i}{j}" if k < 4 else "",
                    ]
                )
            pairs.extend([(base + 3, base + t, int(t < 3)) for t in (0, 1, 2, 4)])
            pairs.extend(
                [(base + 3, 50 * i + 5 * ((j + t) % 10) + 1, 0) for t in (1, 4)]
            )
    folder = Path(__file__).parent / "data/raw"
    folder.mkdir(exist_ok=True, parents=True)
    pd.DataFrame(
        rows,
        columns="issue_id repository title description category status created_at duplicate_group".split(),
    ).to_csv(folder / "issues.csv", index=False)
    pd.DataFrame(pairs, columns="issue_a issue_b is_duplicate".split()).to_csv(
        folder / "duplicate_pairs.csv", index=False
    )


if __name__ == "__main__":
    generate()
