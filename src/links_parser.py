"""Parse links.md into structured data for the web page."""

import re
import os

# Emoji icons per category for visual identification
CATEGORY_ICONS = {
    "Wikis": "📖",
    "Repos": "📦",
    "DevOps Projects": "🏗️",
    "Build Pipelines": "🔨",
    "Release Pipelines": "🚀",
    "Grafana Dashboards": "📊",
    "Azure Data Explorer Dashboards": "🔍",
    "Geneva Metrics": "📈",
    "Incident Management (IcM)": "🚨",
    "Incident Portal (Azure)": "🚨",
    "Azure Portal Resources": "☁️",
    "Azure AI Studio": "🤖",
    "RAI Ops": "⚙️",
    "Identity & Access": "🔐",
    "SharePoint": "📄",
    "Loop Pages": "🔁",
    "Notes": "📝",
}


def parse_links_md(filepath: str) -> list[dict]:
    """Parse links.md and return a list of sections.

    Each section is a dict with:
        - title: str
        - icon: str
        - links: list of dict with 'name' and 'url'
        - notes: list of str (for the Notes section)
    """
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    sections = []
    current_section = None

    # Regex for markdown table rows: | Name | [Link](url) |
    link_pattern = re.compile(
        r"\|\s*(.+?)\s*\|\s*\[.*?\]\((.+?)\)\s*\|"
    )
    # Regex for note bullet points
    note_pattern = re.compile(r"^-\s+\*\*(.+?)\*\*\s*[—–-]\s*(.+)$")

    for line in content.splitlines():
        line = line.rstrip()

        # Detect H2 headers (## Section)
        if line.startswith("## "):
            title = line[3:].strip()
            current_section = {
                "title": title,
                "icon": CATEGORY_ICONS.get(title, "🔗"),
                "links": [],
                "notes": [],
            }
            sections.append(current_section)
            continue

        if current_section is None:
            continue

        # Skip table header/separator rows
        if line.startswith("| ---") or line.startswith("| Name"):
            continue

        # Try matching a link row
        m = link_pattern.match(line)
        if m:
            current_section["links"].append(
                {"name": m.group(1).strip(), "url": m.group(2).strip()}
            )
            continue

        # Try matching a note
        m = note_pattern.match(line)
        if m:
            current_section["notes"].append(f"{m.group(1)} — {m.group(2)}")

    return sections


def get_links() -> list[dict]:
    """Load and return parsed link sections."""
    md_path = os.path.join(os.path.dirname(__file__), "links", "links.md")
    return parse_links_md(md_path)
