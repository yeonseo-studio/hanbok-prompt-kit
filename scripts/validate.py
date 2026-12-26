#!/usr/bin/env python3
"""Validate hanbok-prompt-kit data files.

Checks:
- catalog.json has 60+ items (v0.3 has 63)
- palace-backgrounds.json has 24+ spaces (v0.3 has 25)
- required keys on every item/space
- unique ids, non-empty prompts/negatives/sources
- no personal info tokens (phone, personal name, address) in kit files
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_ITEM = [
    "id", "name_ko", "name_en", "romanization", "category", "era", "context",
    "structure", "key_details", "color_palette", "prompt_block_en",
    "negative_keywords", "facts", "sources",
]
REQUIRED_SPACE = [
    "id", "name_ko", "name_en", "romanization", "category", "location", "era",
    "context", "architecture_dna", "signature_details", "color_palette",
    "prompt_block_en", "negative_keywords", "facts", "sources",
]

FORBIDDEN_PATTERNS = [
    r"010-?\d{4}-?\d{4}",
    r"\+82[-\s]?10",
    r"[A-Za-z0-9._%+-]+@(?:gmail|naver|nate|daum|kakao)\.com",
    r"\d{6}-[1-4]\d{6}",
    # personal legal / real-name tokens and internal tooling names (v0.2 privacy sweep)
    r"혜순",
    r"목연서",
    r"(?i)\bpickle\b",
    r"후추",
    r"handoffs?/",
    r"\(주\)\s?온셀텍",
]

def is_empty(v):
    if v is None:
        return True
    if isinstance(v, str):
        return not v.strip()
    if isinstance(v, (list, dict)):
        return len(v) == 0
    return False

def main():
    errors = []
    catalog = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))
    palace = json.loads((ROOT / "data" / "palace-backgrounds.json").read_text(encoding="utf-8"))

    items = catalog.get("items", [])
    spaces = palace.get("spaces", [])
    if len(items) < 60:
        errors.append(f"catalog items {len(items)} < 60")
    if len(spaces) < 24:
        errors.append(f"palace spaces {len(spaces)} < 24")

    for label, rows, required in (("item", items, REQUIRED_ITEM), ("space", spaces, REQUIRED_SPACE)):
        ids = set()
        for r in rows:
            rid = r.get("id", "<no-id>")
            if rid in ids:
                errors.append(f"duplicate id {rid}")
            ids.add(rid)
            for k in required:
                if k not in r or is_empty(r[k]):
                    errors.append(f"{label} {rid}: missing/empty {k}")
            if len(r.get("negative_keywords", [])) < 3:
                errors.append(f"{label} {rid}: fewer than 3 negative keywords")
            if len(r.get("sources", [])) < 1:
                errors.append(f"{label} {rid}: no sources")

    # personal-info scan across the kit
    text_exts = {".md", ".json", ".py", ".txt"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in text_exts:
            continue
        if path.name == "validate.py":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        text = re.sub(r"https?://\S+", "", text)
        for pat in FORBIDDEN_PATTERNS:
            m = re.search(pat, text)
            if m:
                errors.append(f"forbidden pattern {pat!r} in {path.relative_to(ROOT)}: {m.group(0)}")

    if errors:
        print("VALIDATION FAILED")
        for e in errors:
            print(" -", e)
        return 1
    print(f"OK: {len(items)} catalog items, {len(spaces)} palace spaces; all required keys present; no personal info tokens found.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
