from pathlib import Path

SENTENCE = (
    "Turn each badge into a three-day co-check-in invite: a friend mints a "
    "starter badge and the inviter earns a dated partner badge only if both "
    "check in all three days, making every mint recruit and every streak shared."
)


def main() -> None:
    """Write the one-sentence AgentQuest growth idea for grading."""
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
