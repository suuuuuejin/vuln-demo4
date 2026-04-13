import json
import sys
from pathlib import Path


def load_jsonl(path: Path):
    rows = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows



def in_range(line: int, start: int, end: int) -> bool:
    return start <= line <= end



def score(manifest_rows, report_rows):
    must = [r for r in manifest_rows if r["expected"] == "must_detect"]
    safe = [r for r in manifest_rows if r["expected"] == "should_not_detect"]

    tp = 0
    fn = 0
    fp = 0

    matched_report_indexes = set()

    for item in must:
        found = False
        for idx, rep in enumerate(report_rows):
            if rep.get("cwe") != item.get("cwe"):
                continue
            if rep.get("file") != item.get("file"):
                continue
            if in_range(int(rep.get("line", -1)), int(item["line_start"]), int(item["line_end"])):
                found = True
                matched_report_indexes.add(idx)
                break
        if found:
            tp += 1
        else:
            fn += 1

    for idx, rep in enumerate(report_rows):
        is_false_positive = False
        for item in safe:
            if rep.get("cwe") != item.get("cwe"):
                continue
            if rep.get("file") != item.get("file"):
                continue
            if in_range(int(rep.get("line", -1)), int(item["line_start"]), int(item["line_end"])):
                is_false_positive = True
                break
        if is_false_positive:
            fp += 1

    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) else 0.0

    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
    }



def main():
    if len(sys.argv) != 3:
        print("usage: python tooling/score.py manifests/findings.jsonl report.jsonl")
        sys.exit(1)

    manifest_path = Path(sys.argv[1])
    report_path = Path(sys.argv[2])

    manifest_rows = load_jsonl(manifest_path)
    report_rows = load_jsonl(report_path)
    result = score(manifest_rows, report_rows)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
