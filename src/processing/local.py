"""Bounded JSONL development run; no network access and no Delta claim."""
import argparse
from collections import Counter
import json
from pathlib import Path
from src.ingestion.conversations import digest, normalize
from src.ingestion.provenance import runtime_metadata
from src.evaluation.behavior import turns


def write_jsonl(path, rows):
    with path.open("x", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def run(input_path, output_path, source, revision, limit=100, seed=0):
    if limit < 1:
        raise ValueError("Development limit must be positive")
    output = Path(output_path)
    output.mkdir(parents=True, exist_ok=False)
    bronze, silver, rejected = [], [], []
    seen = set()
    with Path(input_path).open(encoding="utf-8") as handle:
        for index, line in enumerate(handle):
            if index >= limit:
                break
            raw = {"row_index": index, "raw": line.rstrip("\n"), "source": source, "revision": revision}
            bronze.append(raw)
            try:
                conversations = normalize(json.loads(line), source, revision, seed)
                for conversation in conversations:
                    if conversation["content_id"] not in seen:
                        silver.append(conversation)
                        seen.add(conversation["content_id"])
                    else:
                        rejected.append({"row_index": index, "reason": "duplicate", "content_id": conversation["content_id"]})
            except (ValueError, KeyError, TypeError, AttributeError) as error:
                rejected.append({"row_index": index, "reason": type(error).__name__, "detail": str(error)})
    gold = [turn for conversation in silver for turn in turns(conversation)]
    summary = {"turns": len(gold), "candidate_turns": sum(t["candidate"] for t in gold),
               "i_know_occurrences": sum(t["i_know_count"] for t in gold),
               "splits": dict(Counter(c["split"] for c in silver)),
               "note": "Lexical candidate counts, not classified linguistic functions or corpus prevalence"}
    for name, rows in [("bronze", bronze), ("silver", silver), ("gold", gold), ("quarantine", rejected)]:
        write_jsonl(output / f"{name}.jsonl", rows)
    manifest = {"schema_version": 1, "source": source, "revision": revision, "seed": seed,
                "input": str(input_path), "input_subset_hash": digest(bronze), "limit": limit,
                "sampling": "first N input lines; explicitly defined, not representative",
                **runtime_metadata(), "format": "jsonl", "bronze_rows": len(bronze),
                "silver_conversations": len(silver), "quarantine_rows": len(rejected), **summary}
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    print(json.dumps(run(args.input, args.output, args.source, args.revision, args.limit, args.seed), indent=2))


if __name__ == "__main__":
    main()
