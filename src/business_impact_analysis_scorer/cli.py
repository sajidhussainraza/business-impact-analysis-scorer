"""CLI for Business Impact Analysis Scorer."""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from business_impact_analysis_scorer.core import analyze

DEMO = json.loads('[{"system": "Core banking API", "rto_hours": 1, "rpo_hours": 0.25, "revenue_impact_per_hour": 50000, "regulatory_exposure": "high"}, {"system": "HR portal", "rto_hours": 48, "rpo_hours": 24, "revenue_impact_per_hour": 500, "regulatory_exposure": "medium"}, {"system": "Marketing site", "rto_hours": 72, "rpo_hours": 48, "revenue_impact_per_hour": 200, "regulatory_exposure": "low"}]')

def main(argv=None):
    ap = argparse.ArgumentParser(description="Business Impact Analysis Scorer - Cyber Legends")
    ap.add_argument("input", nargs="?", help="JSON input file (see examples/sample.json)")
    ap.add_argument("--demo", action="store_true", help="run with built-in demo data")
    ap.add_argument("--output", help="write JSON report to this file")
    args = ap.parse_args(argv)
    data = DEMO if (args.demo or not args.input) else json.loads(Path(args.input).read_text(encoding="utf-8"))
    text = json.dumps(analyze(data), indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
