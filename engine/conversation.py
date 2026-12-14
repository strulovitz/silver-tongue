"""Deterministic conversation guards from the Engine tuning amendment."""

import re


def split_sentences(text):
    """Split on ., ? or ! followed by whitespace and a capital, or by the end."""
    sentences = []
    start = 0
    for match in re.finditer(r"[.!?](?=\s+[A-Z]|$)", text or ""):
        sentence = text[start:match.end()].strip()
        if sentence:
            sentences.append(sentence)
        start = match.end()
    tail = (text or "")[start:].strip()
    if tail:
        sentences.append(tail)
    return sentences


def limit_sentences(text, maximum):
    sentences = split_sentences(text)
    if len(sentences) <= maximum:
        return text, False
    return " ".join(sentences[:maximum]), True


def named_question_speaker(run, sheets):
    if not run["turns"] or run["turns"][-1]["speaker"] != "OUR_GUY":
        return None
    selected = None
    for sentence in split_sentences(run["turns"][-1]["says"]):
        if not sentence.endswith("?"):
            continue
        for person in sheets["persons"]:
            first_name = person["name"].split()[0]
            if re.search(rf"\b{re.escape(first_name)}\b", sentence, re.IGNORECASE):
                selected = person["id"]
    return selected


def silent_speaker(run, sheets, maximum):
    eligible = []
    for person in sheets["persons"]:
        speaker_id = person["id"]
        last_spoken = -1
        for index, turn in enumerate(run["turns"]):
            if turn["speaker"] == speaker_id:
                last_spoken = index
        silent_for = len(run["turns"]) - last_spoken - 1 if last_spoken >= 0 else len(run["turns"])
        if silent_for >= maximum:
            eligible.append((silent_for, speaker_id))
    if not eligible:
        return None
    return max(eligible, key=lambda item: item[0])[1]


def next_speaker_override(run, sheets, maximum=12):
    return named_question_speaker(run, sheets) or silent_speaker(run, sheets, maximum)
