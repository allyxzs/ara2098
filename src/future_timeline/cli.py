import argparse, json, sys
from .core import analyze, chart_svg, demo_events
from .server import serve

TITLES = {"en": "ARA 2098 — Future Timeline Builder (demo, 2026-12-18)",
          "pt": "ARA 2098 — Construtor de Linhas do Tempo do Futuro (demo, 2026-12-18)",
          "es": "ARA 2098 — Constructor de Líneas de Tiempo del Futuro (demo, 2026-12-18)"}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for e in summary["events"]:
        print(f"- {e['likely']}  [{e['earliest']}..{e['latest']}]  {e['title']:<44} "
              f"{e['domain']:<8} conf {float(e['confidence']):>3.0f}%  evidence {float(e['evidence']):.0f}/5  score {e['score']}")
    print(f"{summary['count']} events · horizon {summary['horizon_start']}–{summary['horizon_end']} · "
          f"avg confidence {summary['avg_confidence']}% · avg band {summary['avg_band_years']} years · "
          f"evidence-weighted score {summary['evidence_weighted_score']} · "
          f"near/mid/far {summary['by_bucket']['near']}/{summary['by_bucket']['mid']}/{summary['by_bucket']['far']} · "
          f"overlapping pairs {summary['overlapping_pairs']}")
    print(f"widest band: {summary['widest_band']} · strongest signal: {summary['strongest_signal']}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara2098 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara2098")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "timeline", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_events()), a.lang); return 0
    if a.cmd == "timeline":
        if not a.arg:
            print("usage: ara2098 timeline exemplo/eventos.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["events"]), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_events()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
