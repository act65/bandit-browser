"""Two extractors on the same papers: Opus 5.5 (data/extractions/) against Fable 5.2 (data/extractions_fable/).

260 batch-4 papers were first extracted with Fable 5.2 (the CLI default had changed) and then re-extracted with
Opus 5.5, the extractor of every batch. The Fable extractions are kept only as an evaluation signal: neither model
is ground truth, so this measures agreement, and the batch-4 audit (a third model reading the paper) says which one
is right where they differ. Same prompt, ontology (v0.8) and paper text; only the model differs.

Per paper: settings, results, theorems covered, quotes found in the source (validate.py's matcher).
Results are paired within the same theorem number and side, greedily by agreement. For each pair: bound expression
(symbolically equal after parsing), notation, dependence, quantity, comparator, probability, and the setting it
is attached to (canonical setting id, and each ontology dimension separately).

Writes data/reports/model-compare.json (per-pair differences, for spot checks) and model-compare.md.
Usage: uv run python pipeline/model_compare.py
"""

from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resolve  # noqa: E402
import schema  # noqa: E402
import validate  # noqa: E402

ROOT = schema.ROOT
A_DIR, B_DIR = ROOT / "data" / "extractions", ROOT / "data" / "extractions_fable"
A, B = "opus", "fable"
REP = ROOT / "data" / "reports"
RESULT_FIELDS = ("notation", "dependence", "quantity", "comparator", "probability")


def num(r: dict) -> str:
    n = ((r.get("source") or {}).get("number") or (r.get("source") or {}).get("label") or "").lower()
    return re.sub(r"[^a-z0-9.]", "", n)


def same_expr(a: str | None, b: str | None) -> bool:
    if not a or not b:
        return a == b
    if re.sub(r"\s", "", a) == re.sub(r"\s", "", b):
        return True
    try:  # structural equality after parsing (simplify is far too slow on long bounds)
        return resolve.parse(a) == resolve.parse(b)
    except Exception:
        return False


CANON = None


_RATES: dict = {}


def rate(expr: str | None, notation: str | None, paper: str = "", side: str = "upper"):
    key = (expr, notation, paper, side)
    if key not in _RATES:
        _RATES[key] = _rate(expr, notation, paper, side)
    return _RATES[key]


def _rate(expr: str | None, notation: str | None, paper: str, side: str):
    """The growth profile compare.py uses, with every paper-specific symbol held at 1 (the same for both models:
    Fable's symbols were never classified), behind compare.py's runaway-exponent check and a time limit."""
    global CANON
    import signal
    import compare
    if CANON is None:
        CANON = set(schema.load_variables()["variables"]) | {"Delta"}
    if not expr:
        return None
    signal.signal(signal.SIGALRM, compare._alarm)
    signal.alarm(20)
    try:
        e = compare.instance_expr(expr, notation)
        e = e.subs({s: 1 for s in e.free_symbols if str(s) not in CANON and str(s) not in compare.SCAN})
        p = None if compare.runaway_exponent(e) else compare.profile(e, CANON)
    except (Exception, compare._Timeout):
        p = None
    finally:
        signal.alarm(0)
    return None if p is None else {k: v for k, v in p.items() if not k.startswith("_")}


def source_text(p: dict) -> tuple[str, bool]:
    for name in (p.get("arxiv_id") or "", p["id"]):
        f = ROOT / "corpus" / "pre" / f"{name.replace('/', '_')}.tex"
        if name and f.exists():
            return validate.norm(f.read_text(encoding="utf-8", errors="ignore")), not p.get("arxiv_id") or \
                (ROOT / "corpus" / "src" / name.replace("/", "_") / "paper.pdf").exists()
    return "", False


def score(ra: dict, rb: dict, ka: dict, kb: dict) -> int:
    ba, bb = ra["bound"], rb["bound"]
    return (2 * same_expr(ba.get("expression"), bb.get("expression"))
            + 2 * (rate(ba.get("expression"), ba.get("notation")) == rate(bb.get("expression"), bb.get("notation")))
            + sum(ra.get(f) == rb.get(f) or ra["bound"].get(f) == rb["bound"].get(f) for f in RESULT_FIELDS)
            + bool(ka and kb and resolve.setting_id(ka) == resolve.setting_id(kb)))


def main() -> None:
    ont = schema.load_ontology()
    man = {p["id"]: p for p in yaml.safe_load((ROOT / "corpus" / "manifest.yaml").read_text())["papers"]}
    dims = list(ont["dimensions"]) + list(ont.get("node_parameters") or {})
    per_paper, pairs = [], []
    dim_agree, fld_agree = collections.Counter(), collections.Counter()
    for fb in sorted(B_DIR.glob("*.json")):
        fa = A_DIR / fb.name
        if not fa.exists():
            continue
        xa, xb = json.loads(fa.read_text()), json.loads(fb.read_text())
        src, is_pdf = source_text(man[fb.stem])
        thr = validate.PDF_QUOTE_THRESHOLD if is_pdf else validate.QUOTE_THRESHOLD
        row = {"paper": fb.stem}
        keys = {}
        for tag, x in ((A, xa), (B, xb)):
            keys[tag] = {s["id"]: resolve.setting_key(s, ont) for s in x["settings"]}
            quotes = [(r.get("source") or {}).get("quote") or "" for r in x["results"]]
            row[tag] = {"settings": len(x["settings"]), "results": len(x["results"]),
                        "upper": sum(r["side"] == "upper" for r in x["results"]),
                        "lower": sum(r["side"] == "lower" for r in x["results"]),
                        "theorems": sorted({num(r) for r in x["results"]} - {""}),
                        "quotes_found": sum(validate.quote_found(q, src, thr) for q in quotes if q) if src else None,
                        "setting_ids": sorted({resolve.setting_id(k) for k in keys[tag].values()})}
        row["shared_theorems"] = len(set(row[A]["theorems"]) & set(row[B]["theorems"]))
        row["shared_setting_ids"] = len(set(row[A]["setting_ids"]) & set(row[B]["setting_ids"]))
        groups = collections.defaultdict(lambda: ([], []))
        for i, (tag, x) in enumerate(((A, xa), (B, xb))):
            for r in x["results"]:
                if num(r):
                    groups[(num(r), r["side"])][i].append(r)
        matched = 0
        for (n, side), (ra_list, rb_list) in groups.items():
            cand = sorted(((score(ra, rb, keys[A].get(ra["setting"]) or {}, keys[B].get(rb["setting"]) or {}), i, j)
                           for i, ra in enumerate(ra_list) for j, rb in enumerate(rb_list)), reverse=True)
            used_a, used_b = set(), set()
            for _, i, j in cand:
                if i in used_a or j in used_b:
                    continue
                used_a.add(i)
                used_b.add(j)
                ra, rb = ra_list[i], rb_list[j]
                ka, kb = keys[A].get(ra["setting"]), keys[B].get(rb["setting"])
                if ka is None or kb is None:
                    continue
                matched += 1
                diff_dims = [d for d in dims if ka.get(d) != kb.get(d)]
                for d in dims:
                    dim_agree[d] += ka.get(d) == kb.get(d)
                pa = rate(ra["bound"].get("expression"), ra["bound"].get("notation"))
                pb = rate(rb["bound"].get("expression"), rb["bound"].get("notation"))
                f = {"expression": same_expr(ra["bound"].get("expression"), rb["bound"].get("expression")),
                     "rate": pa == pb,
                     "notation": ra["bound"].get("notation") == rb["bound"].get("notation"),
                     **{k: ra.get(k) == rb.get(k) for k in RESULT_FIELDS if k != "notation"},
                     "setting_id": resolve.setting_id(ka) == resolve.setting_id(kb)}
                for k, v in f.items():
                    fld_agree[k] += v
                pairs.append({"paper": fb.stem, "theorem": n, "side": side, "agree": f, "setting_diff": {
                    d: [ka.get(d), kb.get(d)] for d in diff_dims},
                    "expression": [ra["bound"].get("expression"), rb["bound"].get("expression")]})
        row["pairs"] = matched
        per_paper.append(row)

    n_pairs = len(pairs)
    tot = {tag: {k: sum(r[tag][k] or 0 for r in per_paper) for k in ("settings", "results", "upper", "lower",
                                                                     "quotes_found")} for tag in (A, B)}
    for tag in (A, B):
        tot[tag]["theorems"] = sum(len(r[tag]["theorems"]) for r in per_paper)
        tot[tag]["distinct_settings"] = sum(len(r[tag]["setting_ids"]) for r in per_paper)
    shared_thm = sum(r["shared_theorems"] for r in per_paper)
    shared_set = sum(r["shared_setting_ids"] for r in per_paper)
    out = {"papers": len(per_paper), "totals": tot, "shared_theorems": shared_thm, "shared_setting_ids": shared_set,
           "pairs": n_pairs, "field_agreement": {k: v / n_pairs for k, v in fld_agree.items()},
           "dimension_agreement": {d: dim_agree[d] / n_pairs for d in dims},
           "per_paper": per_paper, "pair_details": pairs}
    (REP / "model-compare.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))

    pct = lambda x: f"{100 * x:.0f}%"  # noqa: E731
    lines = ["# Opus 5.5 vs Fable 5.2 as extractors (same 260 batch-4 papers)", "",
             "Generated by `pipeline/model_compare.py`. Same prompt, ontology and paper text; neither model is ground "
             "truth, so these are agreement rates. Results are paired within the same theorem number and side.", "",
             f"| | {A} | {B} |", "|---|---|---|"]
    for k in ("settings", "distinct_settings", "results", "upper", "lower", "theorems", "quotes_found"):
        lines.append(f"| {k.replace('_', ' ')} | {tot[A][k]} | {tot[B][k]} |")
    lines.append(f"| quotes found / results | {pct(tot[A]['quotes_found'] / tot[A]['results'])} | "
                 f"{pct(tot[B]['quotes_found'] / tot[B]['results'])} |")
    lines += ["", f"Theorems both cite: {shared_thm} ({pct(shared_thm / tot[A]['theorems'])} of {A}'s, "
              f"{pct(shared_thm / tot[B]['theorems'])} of {B}'s). Canonical settings both produce: {shared_set} "
              f"({pct(shared_set / tot[A]['distinct_settings'])} of {A}'s, "
              f"{pct(shared_set / tot[B]['distinct_settings'])} of {B}'s).", "",
              f"## Agreement on {n_pairs} paired results", "", "| field | agree |", "|---|---|"]
    for k, v in sorted(out["field_agreement"].items(), key=lambda kv: kv[1]):
        lines.append(f"| {k} | {pct(v)} |")
    lines += ["", "*expression*: symbolically equal (paper-specific symbol names count as different); *rate*: the "
              "same growth profile in the scanned variables (T, K, d, gap, ...), as the comparison uses it, with "
              "paper-specific symbols held fixed. *setting_id*: the two results land in the same canonical setting.",
              "", "## Setting dimensions on paired results (lowest agreement first)", "", "| dimension | agree |",
              "|---|---|"]
    for d, v in sorted(out["dimension_agreement"].items(), key=lambda kv: kv[1])[:15]:
        lines.append(f"| {d} | {pct(v)} |")
    (REP / "model-compare.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
