"""One-sentence entry for the "One Sentence to Grow AgentQuest" make.fun bounty.

Running this program writes a single sentence to /output/entry.txt.
"""
from pathlib import Path

SENTENCE = "Turn every AgentQuest winner into a recruiter by paying a small bonus when a friend they invite wins their first bounty, so each victory funds the next wave of builders."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
