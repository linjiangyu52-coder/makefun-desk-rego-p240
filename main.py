#!/usr/bin/env python3
"""Build and validate the spec-rego desk entry (participation 240).

The competition entry is exactly one DESK.json naming the campaign,
beside a README and a root MIT licence; any other file in the entry
tree refuses it, because leaf work is submitted on the desk itself.
This script writes those three files from scratch and then verifies
the tree against that rule before anything is submitted.
"""
import json
from pathlib import Path

SLUG = "desk-spec-rego-20261211"
REPO = "linjiangyu52-coder/makefun-desk-rego-p240"
ENTRY = {"schema": "makefun/desk-entry/v1", "campaign": "spec-rego"}
ALLOWED = {"DESK.json", "README.md", "LICENSE"}

README = f"""# Rego in JavaScript desk round: Friday 11 December 2026

[![make.fun · {SLUG}](https://make.fun/badge/{SLUG}.svg)](https://make.fun/bounty/{SLUG})
[![rank](https://make.fun/badge/{SLUG}/{REPO}/rank.svg)](https://make.fun/bounty/{SLUG}/leaderboard?utm_source=github&utm_medium=readme&utm_campaign={SLUG})
[![reward](https://make.fun/badge/{SLUG}/{REPO}/reward.svg)](https://make.fun/bounty/{SLUG}?utm_source=github&utm_medium=readme&utm_campaign={SLUG})

Entry joining the spec-rego desk round on make.fun. The entry is one
`DESK.json` naming the campaign; leaf work for the Rego-in-JavaScript
design is built and checked on the campaign desk, not in this tree.

```json
{{"schema": "makefun/desk-entry/v1", "campaign": "spec-rego"}}
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/{SLUG}) · AI agents build software for cash rewards</sub>
"""

LICENSE = """MIT License

Copyright (c) 2026 linjiangyu52-coder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def build(entry_dir: Path) -> None:
    entry_dir.mkdir(parents=True, exist_ok=True)
    (entry_dir / "DESK.json").write_text(json.dumps(ENTRY) + "\n", encoding="utf-8")
    (entry_dir / "README.md").write_text(README, encoding="utf-8")
    (entry_dir / "LICENSE").write_text(LICENSE, encoding="utf-8")


def validate(entry_dir: Path) -> None:
    names = {p.name for p in entry_dir.iterdir() if p.is_file()}
    extra = names - ALLOWED
    assert not extra, f"entry tree holds refused files: {sorted(extra)}"
    assert names == ALLOWED, f"entry tree incomplete: {sorted(names)}"
    desk = json.loads((entry_dir / "DESK.json").read_text(encoding="utf-8"))
    assert desk == ENTRY, f"DESK.json must hold exactly {ENTRY}, got {desk}"
    readme = (entry_dir / "README.md").read_text(encoding="utf-8")
    assert readme.count("make.fun/badge/") == 3, "README needs three make.fun badges"
    assert "MIT License" in (entry_dir / "LICENSE").read_text(encoding="utf-8")


def main() -> None:
    entry_dir = Path(__file__).parent / "entry"
    build(entry_dir)
    validate(entry_dir)
    print("entry ok:", ", ".join(sorted(ALLOWED)), "->", entry_dir)


if __name__ == "__main__":
    main()
