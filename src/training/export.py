"""Export reviewed constitutional revisions; no raw corpus response is a target."""
import argparse
import json
from pathlib import Path
from src.ingestion.conversations import digest
from src.processing.local import write_jsonl


def export(records, output):
    buckets = {s: [] for s in ("train", "development", "held_out")}
    groups, identities = {}, set()
    for row in records:
        if row.get("accepted") is not True or not row.get("reviewer") or not row.get("rubric_version"):
            raise ValueError("Each example needs explicit human acceptance, reviewer, and rubric version")
        for field in ("turn_id", "group_id", "source", "revision", "principle_version", "critique", "revised_response"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError(f"Missing {field}")
        if row["turn_id"] in identities:
            raise ValueError("Duplicate turn_id")
        identities.add(row["turn_id"])
        split = row["split"]
        if split not in buckets:
            raise ValueError("Invalid split")
        group = row["group_id"]
        if group in groups and groups[group] != split:
            raise ValueError("Conversation-level split leakage")
        groups[group] = split
        context = row["context"]
        if (not isinstance(context, list) or not context or context[-1].get("role") != "user"
                or any(m.get("role") not in {"system", "user", "assistant", "tool"}
                       or not isinstance(m.get("content"), str) for m in context)):
            raise ValueError("Context must be a conversation ending in a user turn")
        # Full review and provenance are retained in every exported example.
        buckets[split].append(row | {"messages": context + [{"role": "assistant", "content": row["revised_response"]}]})
    path = Path(output)
    path.mkdir(parents=True, exist_ok=False)
    for split, rows in buckets.items():
        write_jsonl(path / f"{split}.jsonl", rows)
    manifest = {"counts": {s: len(rows) for s, rows in buckets.items()},
                "dataset_hash": digest(buckets), "training_file": "train.jsonl",
                "note": "held_out.jsonl must never enter training or training-example selection"}
    (path / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    with open(args.input) as handle:
        rows = [json.loads(line) for line in handle if line.strip()]
    print(json.dumps(export(rows, args.output), indent=2))


if __name__ == "__main__":
    main()
