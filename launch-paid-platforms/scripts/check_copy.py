#!/usr/bin/env python3
"""Check paid launch creative against format limits and risky-claim rules.

Usage:
    python3 check_copy.py copy.json [--limits limits.json]

copy.json is a list of {"platform", "field", "text", "note"?} objects.
Exit code: 0 = no errors, 1 = at least one ERROR, 2 = bad input.
Standard library only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

URL_RE = re.compile(r"https?://\S+")


def measure(text, spec):
    if spec.get("unit") == "bytes":
        return len(text.encode("utf-8")), "bytes"
    if "url_len" in spec:
        text = URL_RE.sub("x" * spec["url_len"], text)
    return len(text), "chars"


def check(drafts, config):
    limits = config["limits"]
    rules = [
        dict(r, _re=re.compile(r["pattern"], re.IGNORECASE | re.MULTILINE))
        for r in config.get("phrase_rules", [])
    ]
    findings = []
    for i, d in enumerate(drafts):
        platform, field, text = d.get("platform"), d.get("field"), d.get("text")
        label = f"[{i}] {platform}.{field}" + (f" ({d['note']})" if d.get("note") else "")
        if not platform or not field or not isinstance(text, str):
            findings.append(("ERROR", label, "entry needs 'platform', 'field' and string 'text'"))
            continue
        spec = limits.get(platform, {}).get(field)
        if spec is None:
            findings.append(("WARNING", label, "no limit defined for this platform/field (phrase rules still applied)"))
            spec = {}
        n, unit = measure(text, spec)
        if "max" in spec and n > spec["max"]:
            findings.append(("ERROR", label, f"{n} {unit} — over the {spec['max']} limit by {n - spec['max']}"))
        elif "soft" in spec and n > spec["soft"]:
            findings.append(("WARNING", label, f"{n} {unit} — over the recommended {spec['soft']}"))
        prefix = spec.get("must_start_with")
        if prefix and not text.startswith(prefix):
            findings.append(("ERROR", label, f"must start with '{prefix}'"))
        if not text.strip():
            findings.append(("ERROR", label, "empty text"))
        for r in rules:
            if "*" in r["platforms"] or platform in r["platforms"]:
                m = r["_re"].search(text)
                if m:
                    findings.append((r["severity"], label, f"'{m.group(0)}' — {r['message']}"))
        d["_len"] = f"{n} {unit}"
    return findings


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drafts")
    ap.add_argument("--limits", default=str(here / "limits.json"))
    args = ap.parse_args()
    try:
        drafts = json.loads(Path(args.drafts).read_text(encoding="utf-8"))
        config = json.loads(Path(args.limits).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"Could not read input: {e}", file=sys.stderr)
        return 2
    if not isinstance(drafts, list):
        print("drafts.json must be a JSON list", file=sys.stderr)
        return 2

    findings = check(drafts, config)
    for d in drafts:
        if isinstance(d, dict) and "_len" in d:
            print(f"  {d['platform']}.{d['field']}: {d['_len']}")
    print()
    errors = [f for f in findings if f[0] == "ERROR"]
    warnings = [f for f in findings if f[0] == "WARNING"]
    for sev, label, msg in errors + warnings:
        print(f"{sev:7} {label}: {msg}")
    print(f"\n{len(drafts)} pieces of copy checked — {len(errors)} error(s), {len(warnings)} warning(s). "
          f"Limits last verified: {config.get('last_verified', 'unknown')}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
