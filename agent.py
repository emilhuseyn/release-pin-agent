"""Release Pin Checker: an OpenMinion agent that checks whether a project downloads a GitHub release safely.

Question it answers: "Every place <consumer> downloads the <producer>@<tag> release assets, is the file checked
against a pinned SHA-256, and do the pins match what GitHub reports for the release?"

Run:  python agent.py gonka-ai/wasmvm v2.2.10-gonka.1 gonka-ai/gonka upgrade-v0.2.17
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from openminion import Agent, ProviderError, tool

import pinscan

HERE = Path(__file__).resolve().parent
CONFIG = HERE / "demo" / ".openminion" / "agents.json"
REPORTS = HERE / "reports"
SESSION_SUFFIX = __import__("os").environ.get("PINS_SESSION_SUFFIX", "1")

INSTRUCTIONS = """/no_think
You are a release-integrity reviewer for build pipelines.
Step 1: call check_release_pins once with the four values the user gives. It returns facts: release digests,
which files pin them, and every download line with whether a checksum check follows.
Step 2: call write_report once. The tool writes the verdict, the asset table and the unchecked lines itself from
the scan, so you only pass `fixes`: two to four short Markdown bullets that tell the maintainers exactly what to
change, naming only files and lines that appear in the scan."""


@tool(min_scope="READ_ONLY", idempotent=True)
def check_release_pins(producer: str, tag: str, consumer: str, ref: str) -> str:
    """Compare a GitHub release's asset digests with the SHA-256 pins and download sites in a consumer repo at a ref."""
    r = pinscan.scan(producer, tag, consumer, ref)
    r["query"] = {"producer": producer, "tag": tag, "consumer": consumer, "ref": ref}
    (REPORTS / "last_scan.json").write_text(json.dumps(r, indent=2), encoding="utf-8")
    slim = {
        "release": r["release"],
        "files_scanned": r["files_scanned"],
        "assets": [{"name": a["name"], "pinned_in": a["pinned_in"]} for a in r["assets"]],
        "unchecked_sites": [f'{s["path"]}:{s["line"]}  {s["text"][:100]}' for s in r["unchecked_sites"]],
        "checked_sites": len(r["download_sites"]) - len(r["unchecked_sites"]),
    }
    return json.dumps(slim)


def render(scan: dict, fixes: str) -> str:
    """Facts come from the scan, never from the model."""
    q = scan["query"]
    unpinned = [a for a in scan["assets"] if not a["pinned_in"]]
    ok = not unpinned and not scan["unchecked_sites"]
    lines = [
        f"# Release pin check: {q['consumer']}@{q['ref'][:12]} downloading {q['producer']}@{q['tag']}",
        "",
        f"**Verdict: {'PASS' if ok else 'FAIL'}**. {len(scan['assets'])} assets, {len(scan['assets']) - len(unpinned)} pinned; "
        f"{len(scan['download_sites'])} download sites, {len(scan['unchecked_sites'])} without a checksum check. "
        f"Release immutable: {scan['release']['immutable']}. Files scanned: {scan['files_scanned']}.",
        "",
        "| Asset | SHA-256 (GitHub digest) | Pinned in |",
        "|---|---|---|",
    ]
    for a in scan["assets"]:
        lines.append(f"| `{a['name']}` | `{(a['sha256'] or 'none')[:12]}...` | {', '.join(a['pinned_in']) or '**not pinned**'} |")
    lines += ["", "## Download sites without a checksum check", ""]
    lines += [f"- `{s['path']}:{s['line']}`: `{s['text']}`" for s in scan["unchecked_sites"]] or ["- none"]
    lines += ["", "## Suggested fixes (model-written)", "", fixes.strip() or "- none", ""]
    return "\n".join(lines)


@tool(min_scope="READ_ONLY")
def write_report(fixes: str) -> str:
    """Write the report for the last scan to reports/. Pass only the fix bullets; the facts are filled in from the scan."""
    scan = json.loads((REPORTS / "last_scan.json").read_text(encoding="utf-8"))
    q = scan["query"]
    out = REPORTS / f"{q['consumer'].split('/')[-1]}-{q['ref'][:12].replace('/', '_')}.md"
    out.write_text(render(scan, fixes), encoding="utf-8")
    return f"saved {out.relative_to(HERE)}"


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    producer, tag, consumer, ref = argv[1:]
    REPORTS.mkdir(exist_ok=True)
    prompt = f"producer={producer} tag={tag} consumer={consumer} ref={ref}. Check the pins, then write the report."
    try:
        with Agent(instructions=INSTRUCTIONS, tools=[check_release_pins, write_report], session_id=f"pins-{consumer}-{ref}-{SESSION_SUFFIX}".replace("/", "_"), config_path=str(CONFIG)) as agent:
            result = agent.run(prompt)
            print(result.text)
            print("session:", result.session_id)
    except ProviderError as exc:
        print(f"provider failed: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
