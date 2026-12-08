"""Adapters retain text and turn order; source-only metadata stays in Bronze."""
import hashlib
import json
import re


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def hh_messages(text):
    parts = re.split(r"(?:^|\n\n)(Human|Assistant):\s*", text)
    if len(parts) < 3:
        raise ValueError("HH transcript has no role boundaries")
    return [{"role": {"Human": "user", "Assistant": "assistant"}[parts[i]],
             "content": parts[i+1].strip()} for i in range(1, len(parts)-1, 2)]


def normalize(record, source, revision, seed=0):
    if not source or not revision:
        raise ValueError("Source and immutable dataset revision are required")
    variants = []
    if "conversation" in record or "messages" in record:
        variants = [("conversation", record.get("conversation", record.get("messages")), record.get("model"))]
    elif "completions" in record and "instruction" in record:
        for i, completion in enumerate(record["completions"]):
            variants.append((str(i), [{"role": "user", "content": record["instruction"]},
                                     {"role": "assistant", "content": completion["response"]}], completion.get("model")))
    elif "chosen" in record and "rejected" in record:
        variants = [(key, hh_messages(record[key]), record.get("model_type"))
                    for key in ("chosen", "rejected")]
    elif "transcript" in record:
        variants = [("transcript", hh_messages(record["transcript"]), record.get("model_type"))]
    elif "prompt" in record:
        variants = [("prompt_only", [{"role": "user", "content": record["prompt"]}], None)]
    else:
        raise ValueError("Unsupported conversation schema")
    if not variants:
        raise ValueError("Record has no conversation variants")
    output = []
    for variant, raw_messages, model in variants:
        if not isinstance(raw_messages, list) or not raw_messages:
            raise ValueError("Messages must be a nonempty list")
        messages = []
        for message in raw_messages:
            role, content = message["role"], message["content"]
            if role not in {"user", "assistant", "system", "tool"} or not isinstance(content, str):
                raise ValueError("Unsupported role or non-string content")
            messages.append({"role": role, "content": content})
        users = [m["content"] for m in messages if m["role"] == "user"]
        if not users or not users[0].strip():
            raise ValueError("Missing or empty initial user input")
        # Conservative grouping keeps repeated roots, branches, and completions together,
        # even across corpora. This may group unrelated generic greetings together.
        group_id = digest(" ".join(users[0].casefold().split()))
        bucket = int(digest([seed, group_id])[:16], 16) % 100
        content_id = digest([messages, model])
        output.append({"conversation_id": digest([source, revision, content_id]),
                       "content_id": content_id, "group_id": group_id,
                       "source": source, "revision": revision,
                       "source_id": str(record.get("conversation_hash") or record.get("conversation_id") or record.get("id") or digest(record)),
                       "variant": variant, "model": model,
                       "language": record.get("language"),
                       "split": "train" if bucket < 80 else "development" if bucket < 90 else "held_out",
                       "messages": messages})
    return output
