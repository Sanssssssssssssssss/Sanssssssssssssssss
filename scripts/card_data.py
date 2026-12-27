"""Read the source SVG cards produced by the pinned profile workflow."""

import re
import xml.etree.ElementTree as ET
from pathlib import Path


def read_cards(assets: Path) -> tuple[dict[str, int], list[tuple[str, float]]]:
    """Return exact activity counts and percentages among the displayed languages."""
    # The visible commit count is abbreviated (e.g. 1.4k). The description is exact.
    description = ET.parse(assets / "stats.svg").findtext("{*}desc") or ""
    counts = re.fullmatch(
        r"Total Stars Earned: (?P<stars>[0-9]+), "
        r"Total Commits \(last year\)\s*:\s*(?P<commits>[0-9]+), "
        r"Total PRs: (?P<prs>[0-9]+), "
        r"Contributed to \(last year\): (?P<contribs>[0-9]+)",
        " ".join(description.split()),
    )
    if not counts:
        raise ValueError("Missing or unrecognized activity data in stats.svg")

    card = ET.parse(assets / "languages.svg")
    languages = []
    seen = set()
    for label in card.findall(".//{*}text[@data-testid='lang-name']"):
        text = " ".join((label.text or "").split())
        match = re.fullmatch(r"([^%]+) ([0-9]+(?:\.[0-9]{1,2})?)%", text)
        if not match:
            raise ValueError("Invalid language label in languages.svg")
        name, value = match.groups()
        share = float(value)
        if name in seen or share > 100:
            raise ValueError("Duplicate language or invalid percentage in languages.svg")
        seen.add(name)
        languages.append((name, share))

    # Each share is rounded to the nearest hundredth of a percentage point.
    total = sum(round(share * 100) for _, share in languages)
    if not 1 <= len(languages) <= 6 or abs(total - 10000) > len(languages) / 2:
        raise ValueError("Incomplete language distribution in languages.svg")
    return {key: int(value) for key, value in counts.groupdict().items()}, languages
