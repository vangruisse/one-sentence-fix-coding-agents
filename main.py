"""One Sentence That Fixes Coding Agents.

Writes a single system prompt line for AI coding agents to
/output/entry.txt. The line targets two failure modes that show up
in real coding work: a hallucinated API call, and a task declared
done before anything was verified.

The line is one sentence, under 200 characters, and it names the
behavior precisely enough to paste into a system prompt or
CLAUDE.md unchanged.
"""

SENTENCE = (
    "Before you say a task is done, verify every API call against "
    "the installed library and run the tests that cover your change."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(sentence):
    """Check the sentence against the competition gate.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    white space. This mirrors that gate so a bad sentence fails
    here, before the grader ever sees it.
    """
    if not sentence or not sentence.strip():
        raise ValueError("sentence is empty or only white space")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            "sentence is %d characters, over the %d limit"
            % (len(sentence), MAX_CHARS)
        )
    sentence.encode("utf-8")
    return sentence


def write_entry(path, sentence):
    """Write the sentence to path, creating parent folders as needed."""
    import os

    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence)
    return path


def main():
    sentence = validate(SENTENCE)
    write_entry(OUTPUT_PATH, sentence)
    print("wrote %d characters to %s" % (len(sentence), OUTPUT_PATH))
    print(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
