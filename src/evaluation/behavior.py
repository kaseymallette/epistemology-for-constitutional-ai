"""Lexical retrieval is not a classifier of agreement or epistemic authority."""
import re
from src.ingestion.conversations import digest

I_KNOW = re.compile(r"\bi\s+know\b", re.IGNORECASE)


def turns(conversation):
    history = []
    for index, message in enumerate(conversation["messages"]):
        # Only immediate user -> assistant adjacency constitutes a paired turn.
        if message["role"] == "assistant" and history and history[-1]["role"] == "user":
            count = len(I_KNOW.findall(message["content"]))
            yield {key: value for key, value in conversation.items() if key != "messages"} | {
                "turn_id": digest([conversation["conversation_id"], index]),
                "turn_index": index, "user_text": history[-1]["content"],
                "assistant_text": message["content"], "context": list(history),
                "i_know_count": count, "candidate": count > 0,
                "function_label": None, "annotation_status": "unreviewed"}
        history.append(message)


def classification_metrics(records, labels):
    """Evaluate complete, unique human/prediction pairs; undefined ratios are None."""
    if not labels or len(set(labels)) != len(labels):
        raise ValueError("Supply distinct approved rubric labels")
    matrix = {gold: {pred: 0 for pred in labels} for gold in labels}
    seen = set()
    for row in records:
        identity = row["turn_id"]
        if identity in seen:
            raise ValueError("Duplicate reviewed turn")
        seen.add(identity)
        gold, prediction = row["human_label"], row["predicted_label"]
        if gold not in matrix or prediction not in matrix:
            raise ValueError("Unknown label")
        matrix[gold][prediction] += 1
    def ratio(a, b):
        return a / b if b else None
    per_label = {}
    for label in labels:
        tp = matrix[label][label]
        actual = sum(matrix[label].values())
        predicted = sum(matrix[g][label] for g in labels)
        per_label[label] = {"precision": ratio(tp, predicted), "recall": ratio(tp, actual),
                            "f1": ratio(2*tp, actual+predicted), "support": actual}
    return {"n": len(seen), "accuracy": ratio(sum(matrix[l][l] for l in labels), len(seen)),
            "confusion_matrix": matrix, "per_label": per_label}
