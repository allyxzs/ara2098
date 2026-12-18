"""Core of ARA 2098 Future Timeline Builder.

Evidence-based future timelines: each event carries an earliest / likely /
latest year band, a confidence (0-100) and an evidence strength (0-5).
The analysis sorts events, measures band widths, horizon buckets,
overlaps and an evidence-weighted confidence. Deterministic, offline.
"""
from collections import Counter

DOMAINS = {"robots", "ai", "energy", "health", "space", "climate", "work", "cities"}
REFERENCE_YEAR = 2026


def validate(events):
    if not events:
        raise ValueError("no events")
    for e in events:
        if not e.get("title"):
            raise ValueError("event without title")
        if e.get("domain") not in DOMAINS:
            raise ValueError(f"unknown domain: {e.get('domain')}")
        early, likely, late = int(e["earliest"]), int(e["likely"]), int(e["latest"])
        if not (early <= likely <= late):
            raise ValueError(f"band out of order: {e['title']}")
        if early < REFERENCE_YEAR:
            raise ValueError(f"earliest before {REFERENCE_YEAR}: {e['title']}")
        if not (0 <= float(e["confidence"]) <= 100):
            raise ValueError(f"confidence out of range: {e['title']}")
        if not (0 <= float(e["evidence"]) <= 5):
            raise ValueError(f"evidence out of range: {e['title']}")


def bucket(likely):
    if likely <= 2035:
        return "near"
    if likely <= 2050:
        return "mid"
    return "far"


def enrich(e):
    early, likely, late = int(e["earliest"]), int(e["likely"]), int(e["latest"])
    width = late - early
    return dict(e, earliest=early, likely=likely, latest=late,
                band_years=width, bucket=bucket(likely),
                skew=round((likely - early) / width, 2) if width else 0.5,
                score=round(float(e["confidence"]) * (0.5 + float(e["evidence"]) / 10.0), 1))


def analyze(events):
    validate(events)
    ordered = sorted((enrich(e) for e in events), key=lambda e: (e["likely"], e["title"]))
    n = len(ordered)
    avg_conf = round(sum(float(e["confidence"]) for e in ordered) / n, 1)
    avg_band = round(sum(e["band_years"] for e in ordered) / n, 1)
    weighted = round(sum(e["score"] for e in ordered) / n, 1)
    overlaps = 0
    for i, a in enumerate(ordered):
        for b in ordered[i + 1:]:
            if a["earliest"] <= b["latest"] and b["earliest"] <= a["latest"]:
                overlaps += 1
    by_domain = dict(sorted(Counter(e["domain"] for e in ordered).items()))
    by_bucket = {k: sum(1 for e in ordered if e["bucket"] == k) for k in ("near", "mid", "far")}
    widest = max(ordered, key=lambda e: e["band_years"])
    surest = max(ordered, key=lambda e: e["score"])
    return {
        "agent": "ara2098", "date": "2026-12-18", "reference_year": REFERENCE_YEAR,
        "count": n, "horizon_start": min(e["earliest"] for e in ordered),
        "horizon_end": max(e["latest"] for e in ordered),
        "avg_confidence": avg_conf, "avg_band_years": avg_band,
        "evidence_weighted_score": weighted, "overlapping_pairs": overlaps,
        "by_domain": by_domain, "by_bucket": by_bucket,
        "widest_band": widest["title"], "strongest_signal": surest["title"],
        "events": ordered,
    }


def filter_events(events, domain=None, bucket_=None, min_confidence=None):
    validate(events)
    out = [enrich(e) for e in events]
    if domain:
        out = [e for e in out if e["domain"] == domain]
    if bucket_:
        out = [e for e in out if e["bucket"] == bucket_]
    if min_confidence is not None:
        out = [e for e in out if float(e["confidence"]) >= min_confidence]
    return sorted(out, key=lambda e: e["likely"])


def demo_events():
    return [
        {"title": "Home robot in 1 in 10 homes", "domain": "robots", "earliest": 2029, "likely": 2034, "latest": 2042, "confidence": 58, "evidence": 3},
        {"title": "Robotaxis in most large cities", "domain": "cities", "earliest": 2028, "likely": 2032, "latest": 2038, "confidence": 66, "evidence": 4},
        {"title": "AI tutors as default homework help", "domain": "ai", "earliest": 2027, "likely": 2030, "latest": 2035, "confidence": 74, "evidence": 4},
        {"title": "Grid batteries cheaper than gas peakers", "domain": "energy", "earliest": 2027, "likely": 2029, "latest": 2033, "confidence": 71, "evidence": 4},
        {"title": "Lab-grown meat at price parity", "domain": "climate", "earliest": 2030, "likely": 2038, "latest": 2050, "confidence": 45, "evidence": 2},
        {"title": "Permanent crewed Moon base", "domain": "space", "earliest": 2030, "likely": 2036, "latest": 2045, "confidence": 52, "evidence": 3},
        {"title": "Blood test screens 20 cancers", "domain": "health", "earliest": 2028, "likely": 2033, "latest": 2040, "confidence": 63, "evidence": 3},
        {"title": "Four-day week in half of office jobs", "domain": "work", "earliest": 2032, "likely": 2042, "latest": 2060, "confidence": 38, "evidence": 2},
    ]


def chart_svg(events):
    s = analyze(events)
    ordered = s["events"]
    x0, x1 = 2026, max(2062, s["horizon_end"])
    def X(year):
        return 300 + (year - x0) / (x1 - x0) * 520
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 520" role="img" aria-label="Future timeline uncertainty fan">',
           '<rect width="880" height="520" fill="#160a1c"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#fdf4ff">ARA 2098 — Timeline uncertainty fan</text>']
    for year in range(2030, x1 + 1, 10):
        out.append(f'<line x1="{X(year):.1f}" y1="70" x2="{X(year):.1f}" y2="470" stroke="#4a2545" stroke-width="1"/>')
        out.append(f'<text x="{X(year)-16:.1f}" y="492" font-family="monospace" font-size="13" fill="#f0abfc">{year}</text>')
    for i, e in enumerate(ordered):
        y = 92 + i * 46
        out.append(f'<text x="36" y="{y+5}" font-family="monospace" font-size="13" fill="#fae8ff">{e["title"][:34]}</text>')
        out.append(f'<rect x="{X(e["earliest"]):.1f}" y="{y-9}" width="{X(e["latest"])-X(e["earliest"]):.1f}" height="18" rx="9" fill="#e879f9" opacity="0.35"/>')
        out.append(f'<circle cx="{X(e["likely"]):.1f}" cy="{y}" r="8" fill="#e879f9" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<text x="{X(e["latest"])+10:.1f}" y="{y+5}" font-family="monospace" font-size="13" fill="#f0abfc">{e["likely"]} · {float(e["confidence"]):.0f}%</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
