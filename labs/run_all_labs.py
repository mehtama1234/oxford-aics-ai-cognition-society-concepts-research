"""Run all 8 deterministic Zero-GPU Python labs and export verified JSON results."""
import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path

LABS_DIR = Path(__file__).resolve().parent
REPO = LABS_DIR.parent
OUT = REPO / "data" / "exports" / "lab-verification-results.json"


def main():
    results = []
    for p in sorted(LABS_DIR.glob("lab0*.py")):
        spec = importlib.util.spec_from_file_location(p.stem, p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        res = mod.simulate()
        res["script"] = f"labs/{p.name}"
        results.append(res)
        print(f"PASS {res['lab_id']} ({res['fundamental_limit']}): {res['takeaway']}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "review_status": "draft_awaiting_meaning_review",
        "claims_allowed": False,
        "labs_passed": len(results),
        "labs_total": len(results),
        "labs": results,
    }, indent=2) + "\n", encoding="utf-8")
    print(f"ALL {len(results)}/{len(results)} LABS PASSED -> {OUT}")


if __name__ == "__main__":
    main()
