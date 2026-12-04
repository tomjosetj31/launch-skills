#!/usr/bin/env python3
"""Check launch drafts against platform character limits and phrase rules.

Usage:
    python3 check_drafts.py drafts.json [--source source.md] [--limits limits.json]

drafts.json is a list of {"platform", "field", "text", "note"?} objects.
--source is a file with the person's own words (their messages, verbatim). Claim
rules then skip wording the person used themselves and flag the rest as CLAIM:
likely unstated facts to resolve in claims.md (quote the source or use a
[placeholder]). Without --source every claim match is flagged.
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


def norm(text):
    return re.sub(r"[^a-z0-9%$]+", " ", text.lower()).strip()


def in_source(match, source_norm):
    m = norm(match)
    return bool(m) and f" {m} " in f" {source_norm} "


def numbers_in_source(match, source):
    nums = re.findall(r"\d[\d,.]*", match)
    src = {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,.]*", source)}
    return bool(nums) and all(n.replace(",", "").rstrip(".") in src for n in nums)


def check(drafts, config, source=None):
    source_norm = norm(source) if source else None
    claim_rules = [
        dict(r, _re=re.compile(r["pattern"], re.MULTILINE | (0 if r.get("case_sensitive") else re.IGNORECASE)))
        for r in config.get("claim_rules", [])
    ]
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
            if platform in r["platforms"]:
                m = r["_re"].search(text)
                if m:
                    findings.append((r["severity"], label, f"'{m.group(0)}' — {r['message']}"))
        for r in claim_rules:
            if platform not in r["platforms"]:
                continue
            for m in r["_re"].finditer(text):
                hit = m.group(0)
                if not r.get("always") and source_norm is not None and (
                    numbers_in_source(hit, source) if r.get("match_numbers") else in_source(hit, source_norm)
                ):
                    continue
                if "[" in text[max(0, m.start() - 40):m.start()] and "]" in text[m.end():m.end() + 40]:
                    continue  # already inside a [placeholder]
                start = text.rfind("\n", 0, m.start()) + 1
                end = text.find("\n", m.end())
                line = text[start:end if end != -1 else len(text)].strip()
                findings.append(("CLAIM", label, f"'{hit}' — {r['message']}  ↳ \"{line[:140]}\""))
        d["_len"] = f"{n} {unit}"
    return findings


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("drafts")
    ap.add_argument("--limits", default=str(here / "limits.json"))
    ap.add_argument("--source", help="file with the person's own words, verbatim")
    args = ap.parse_args()
    try:
        drafts = json.loads(Path(args.drafts).read_text(encoding="utf-8"))
        config = json.loads(Path(args.limits).read_text(encoding="utf-8"))
        source = Path(args.source).read_text(encoding="utf-8") if args.source else None
    except (OSError, json.JSONDecodeError) as e:
        print(f"Could not read input: {e}", file=sys.stderr)
        return 2
    if not isinstance(drafts, list):
        print("drafts.json must be a JSON list", file=sys.stderr)
        return 2

    findings = check(drafts, config, source)
    for d in drafts:
        if isinstance(d, dict) and "_len" in d:
            print(f"  {d['platform']}.{d['field']}: {d['_len']}")
    print()
    errors = [f for f in findings if f[0] == "ERROR"]
    warnings = [f for f in findings if f[0] == "WARNING"]
    claims = [f for f in findings if f[0] == "CLAIM"]
    for sev, label, msg in errors + warnings + claims:
        print(f"{sev:7} {label}: {msg}")
    print(f"\n{len(drafts)} drafts checked — {len(errors)} error(s), {len(warnings)} warning(s), "
          f"{len(claims)} claim(s) to resolve in claims.md{'' if source is not None else ' (no --source given)'}. "
          f"Limits last verified: {config.get('last_verified', 'unknown')}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
