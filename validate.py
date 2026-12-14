"""Capture paired Gemini outputs for manual review against the case sources."""
import json
import sys
from pathlib import Path

from app import CASES, MODEL, api_key, ask_gemini


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python validate.py RESULTS.json")
    key = api_key()
    if not key:
        raise SystemExit("Set GEMINI_API_KEY before running live validation.")
    output = Path(sys.argv[1])
    with output.open("x") as report:
        results = []
        for case in CASES:
            farm = {name: case[name] for name in ("country", "region", "crop", "stage", "priority", "question")}
            result = {"case": case["name"], "farm": farm, "source": case["url"]}
            for version in ("baseline", "optimized"):
                try:
                    result[version] = ask_gemini(
                        key, farm, case if version == "optimized" else None,
                        baseline=version == "baseline",
                    )
                except Exception as exc:
                    response = getattr(exc, "response", None)
                    result[version] = {"error": type(exc).__name__, "http_status": getattr(response, "status_code", None)}
            results.append(result)
            report.seek(0)
            json.dump({"model": MODEL, "results": results}, report, indent=2, ensure_ascii=False)
            report.truncate()
            report.flush()
            print(f"Recorded {case['name']}", flush=True)


if __name__ == "__main__":
    main()
