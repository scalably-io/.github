import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REQUIRED = [
    "profile/README.md", "SECURITY.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SUPPORT.md",
    ".github/ISSUE_TEMPLATE/bug_report.md", ".github/ISSUE_TEMPLATE/feature_request.md",
    ".github/ISSUE_TEMPLATE/config.yml", ".github/PULL_REQUEST_TEMPLATE.md",
]

def test_required_files_exist():
    missing = [p for p in REQUIRED if not (REPO / p).is_file()]
    assert missing == []

def test_no_em_dashes_and_contact_present():
    for p in REQUIRED:
        text = (REPO / p).read_text(encoding="utf-8")
        assert "—" not in text, p
    assert "hello@scalably.io" in (REPO / "SECURITY.md").read_text(encoding="utf-8")
    assert "hello@scalably.io" in (REPO / "SUPPORT.md").read_text(encoding="utf-8")

def test_profile_links_galleries():
    text = (REPO / "profile/README.md").read_text(encoding="utf-8")
    for url in ("https://scalably.io/skills/", "https://github.com/scalably-io/agent-skills", "https://github.com/scalably-io/shopify-mcp"):
        assert url in text
